from datetime import datetime 
import traceback
from utils.load_with_retry import load_with_retry
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
from config.create_driver import create_driver
from  config.safe_quit import safe_quit
import asyncio

def parse_date(date_text):
    date_text = date_text.strip()
    date_text = date_text.replace("Date:", "").strip()

    formats = [
        "%d-%m-%Y",
        "%d.%m.%Y",
        "%d/%m/%Y",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_text, fmt).date()
        except ValueError:
            continue

    return None


async def scrape_website(url: str):
    driver = None
    try:

        driver = await create_driver()
        
        if not await load_with_retry(driver, url,html_element = "table",part="south_india" ,retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []

        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)

        soup = BeautifulSoup(html, "html.parser")

        announcementsLists = soup.find("table").find("tbody").find_all("tr")

        announcements = []

        today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

        for announcement in announcementsLists[1:]:
            columns = announcement.find_all("td")

            if len(columns) < 4:
                print(f"Skipping row with {len(columns)} columns")
                continue

            date_el = columns[0]
            title_el = columns[2]
            link_el = columns[3]

            date_text = date_el.get_text(strip=True)
            title_text = title_el.get_text(strip=True)
            link_text = link_el.find("a")["href"] if link_el.find("a") else None

            if link_el is None or link_el.find("a") is None or title_el is None or title_el.get_text(strip=True) == "" or date_el is None or date_el.get_text(strip=True) == "":
                continue

            title = title_el.get_text(strip=True)
            date = parse_date(date_text)

            if date == today :
                announcements.append({
                    "title" :title,
                    "pdf_link" : link_text,
                })

        
        return announcements

    except Exception as e:
        print(f"Error scraping website: {e}")
        print("Error:", repr(e))
        traceback.print_exc()
        await safe_quit(driver=driver)
        return []
