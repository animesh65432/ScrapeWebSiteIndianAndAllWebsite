from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.parse import urljoin
import asyncio
from bs4 import BeautifulSoup
from utils.load_with_retry import load_with_retry
from config.create_driver import create_driver


async def scrape_website(url: str):
    driver = None
    try:
        driver = await create_driver()

        if not await load_with_retry(driver, url, html_element="table",
                                     part="south_india", retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            return []

        loop = asyncio.get_running_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)
        soup = BeautifulSoup(html, "html.parser")

        today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
        announcements = []

        for row in soup.select("table tbody tr"):
            title_td = row.select_one("td.views-field-title")
            date_td = row.select_one("td.views-field-created")
            if not title_td or not date_td:
                continue

            try:
                published = datetime.strptime(date_td.get_text(strip=True), "%d-%m-%Y").date()
            except ValueError:
                print("⚠️ Bad date:", date_td.get_text(strip=True))
                continue

            if published != today:
                continue

            file_link = row.select_one("td.views-field-field-file a")

            announcements.append({
                "title": " ".join(title_td.get_text().split()),
                "pdf_url": urljoin(url, file_link["href"]) if file_link else None,
                "state": "Kerala"
            })

        return announcements

    except Exception as e:
        print(f"Error scraping website: {e}")
        return []