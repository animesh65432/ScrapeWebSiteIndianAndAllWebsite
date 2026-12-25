from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from config.create_driver import create_driver
from bs4 import BeautifulSoup
from datetime import datetime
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

        annoucements = soup.find("div", class_="card-listing").find("ul").find_all("li")
        results = []

        print(annoucements,"announcements")

        for announcement in annoucements:
            title_el = announcement.find("div", class_="tab-title")
            date_el = announcement.find("div", class_="tab-date")
            link_el = announcement.find("a", class_="tab-view")
            
            if not title_el or not date_el:
                continue
            
            date_text = date_el.get_text(" ", strip=True)
            date_match = re.search(r"Date:\s*(\d{1,2})\s+([A-Za-z]+),\s*(\d{4})",date_text)
            
            if date_match:
                notice_date = datetime.strptime(date_match.group(0).replace("Date:", "").strip(),"%d %B, %Y").date()
                print(f"Date: {notice_date}")
            else:
                print(f"Unmatched date text: {date_text!r}")
                continue

            link = urljoin(url, link_el["href"]) if link_el and link_el.get("href") else ""

            if notice_date == datetime.now(ZoneInfo("Asia/Kolkata")).date():
                results.append({
                    "title": title_el.get_text(strip=True),
                    "pdf_url": link,
                    "state": "Delhi",
                    "date": notice_date.isoformat()
                })
                
        return results
    
    except Exception as e:
        print("Scraping Error:", str(e))
        if driver:
            await safe_quit(driver=driver)
        return []