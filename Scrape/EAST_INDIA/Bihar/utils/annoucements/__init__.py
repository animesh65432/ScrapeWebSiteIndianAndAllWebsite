from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from config.create_driver import create_driver
from bs4 import BeautifulSoup
from datetime import datetime
from utils.load_with_retry import load_with_retry
from config.safe_quit import safe_quit
import asyncio

async def scrape_website(url: str,base_url:str):
    driver = None
    try:
        driver = await create_driver()
        
        if not await load_with_retry(driver, url,html_element="div",part="east_India" ,retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []
        
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)
        
        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, 'html.parser')

        annocumentsLists = soup.find("div",class_="card-body").find("table").find("tbody").find_all("tr")

        announcements = []

        for announcement in annocumentsLists :
            announcement_row = announcement.find_all("td")
            date_text = announcement_row[1].get_text(strip=True)
            title = announcement_row[3].getText(strip=True)
            link_el = announcement_row[4].find("a").get("href")
            pdf_url = urljoin(base_url, link_el)

            parsed_date = datetime.strptime(date_text, "%d %b %Y").date()
            today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

            if parsed_date == today:
                announcements.append({
                    "title": title,
                    "pdf_url": pdf_url,
                    "state" :"Bihar"
                })

        return announcements
        
    except Exception as e:
        await safe_quit(driver=driver)
        driver = None
        print(f"Bihar Utils scrape_website error: {e}")
        return []
