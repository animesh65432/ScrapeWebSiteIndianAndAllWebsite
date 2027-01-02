import asyncio
import traceback
from datetime import datetime
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry


async def scrape_website(url):
    driver = None
    try:
        driver = await create_driver()

        if not await load_with_retry(
            driver, url, html_element="div.circularfilename a", retries=3, delay=3
        ):
            print("❌ Page failed to load after 3 retries")
            return []

        loop = asyncio.get_running_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)
        soup = BeautifulSoup(html, "html.parser")

        announcements = []
        for link in soup.select("div.circularfilename a[href]"):
            row = link.find_parent("div", class_="row")
            date_tag = row.select_one("div.circularpubdate p") if row else None

            date = None
            if date_tag:
                try:
                    date = datetime.strptime(
                        date_tag.get_text(strip=True), "%d/%m/%Y"
                    ).date().isoformat()
                except ValueError:
                    pass

            today = datetime.now().date()

            if date != today :
                continue

            announcements.append({
                "title": link.get_text(" ", strip=True),
                "url": urljoin(url, link["href"].strip()),
                "date": date,
            })

        return announcements

    except Exception as e:
        print(f"Scraping Error: {e}")
        traceback.print_exc()
        return []
