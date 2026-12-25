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

        if not await load_with_retry(driver, url, html_element="table", part="north_India", retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            driver = None
            return []
    
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)
        await safe_quit(driver=driver)
        driver = None
        soup = BeautifulSoup(html, "html.parser")

        rows = soup.find("table").find("tbody").find_all("tr")

        today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
        results = []

        for row in rows:
            cols = row.find_all("td")
            if len(cols) < 4:
                continue

            link = cols[1].find("a")
            date_text = cols[3].get_text(strip=True)

            try:
                published = datetime.strptime(date_text, "%d/%m/%Y").date()
            except ValueError:
                continue  

            if published != today or not link or not link.get("href"):
                continue

            results.append({
                "title": link.get_text(strip=True),
                "pdf_link": urljoin(url, link["href"]),
                "date": published.isoformat(),
                "state": "Chandigarh"
            })

        print(f"✅ Chandigarh: Added {results} announcements")

        return results
    except Exception as e:
        print("Scraping Error:", str(e))
        if driver:
            await safe_quit(driver=driver)
        return []