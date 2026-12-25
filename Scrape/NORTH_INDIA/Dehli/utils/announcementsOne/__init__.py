from urllib.parse import urljoin
from zoneinfo import ZoneInfo

from config.create_driver import create_driver
from bs4 import BeautifulSoup
from datetime import datetime, timedelta 
import re
from utils.load_with_retry import load_with_retry
from config.safe_quit import safe_quit
import asyncio


async def scrape_website(url: str):
    driver = None
    try:
        driver = await create_driver()

        if not await load_with_retry(driver, url, html_element=".notification-view", part="north_India", retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            driver = None
            return []
    
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None
        
        soup = BeautifulSoup(html, "html.parser")
        results = []

        notificationAll = soup.find("div",{"class" :"card-listing"}).find("ul").find_all("li")

        for notification in notificationAll:
            title = notification.find("div", class_="tab-title").get_text(strip=True)
            date_text = notification.find("div", class_="tab-date").get_text(strip=True)
            link_el = notification.find("a", {"class": "tab-view"})
            date_match = re.search(r"Date:\s*(\d{2}-\d{2}-\d{4})", date_text)
            date = datetime.strptime(date_match.group(1), "%d-%m-%Y").date()
            check_date = datetime.now(ZoneInfo("Asia/Kolkata")).date()
            link = link_el.get("href")
            full_url = urljoin("https://dsssb.delhi.gov.in", link)

            if date == check_date:
                results.append({
                    "title": title,
                    "date": date.isoformat(),
                    "share_url": full_url,
                    "state": "Delhi"
                })
                  
        return results
        
    except Exception as e:
        print("Scraping Error:", str(e))
        if driver:
            await safe_quit(driver=driver)
        return []