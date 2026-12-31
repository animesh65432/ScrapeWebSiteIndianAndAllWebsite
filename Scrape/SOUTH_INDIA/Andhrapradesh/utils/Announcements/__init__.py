from datetime import datetime
from zoneinfo import ZoneInfo
from config.create_driver import create_driver
from bs4 import BeautifulSoup
import re
from datetime import datetime
from utils.load_with_retry import load_with_retry
from  config.safe_quit import safe_quit
import asyncio

DATE_RE = re.compile(r"Dated\s*[:.\-]?\s*(\d{1,2})[./-](\d{1,2})[./-](\d{4})", re.I)

def extract_date(text):
    match = DATE_RE.search(text)
    if not match:
        return None
    day, month, year = map(int, match.groups())
    try:
        return datetime(year, month, day).date()
    except ValueError: 
        return None

async def scrape_website(url: str):
    driver = None
    try:
        driver = await create_driver()

        if not await load_with_retry(driver, url, html_element="div",part="south_india",retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []

        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, "html.parser")

        notices = []

        annocementsLists = soup.find("div",{"class" :"col-xs-12 col-sm-8 text_a"}).find("ul").find_all("li")
        today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
        
        for annocement in annocementsLists:
            title_el = annocement.find("a")

            if not title_el or not title_el.get("href"):
                continue

            title = title_el.get_text(" ", strip=True)
            date = extract_date(title)

            if date != today:
                continue

            data = {
                "title": title,
                "pdf_link": title_el["href"],
                "state": "Andhra Pradesh",
            }

            notices.append(data)

        return notices

    except Exception as e:
        print("Scraping Error:", str(e))

        await safe_quit(driver=driver)

        return []
