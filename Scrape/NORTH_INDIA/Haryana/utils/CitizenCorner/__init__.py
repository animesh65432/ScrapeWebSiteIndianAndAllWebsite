import asyncio
from datetime import datetime
from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
from config.create_driver import create_driver
from config.safe_quit import safe_quit
from utils.load_with_retry import load_with_retry


async def scrape_website(url):
    driver = None
    try:

        driver = await create_driver()

        if not await load_with_retry(
            driver, url, html_element="table", part="north_India", retries=3, delay=3
        ):
            print("❌ Page failed to load after 3 retries")
            return []

        loop = asyncio.get_running_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, "html.parser")

        announcementLists = soup.find("table").find("tbody").find_all("tr")

        results = []

        for announcement in announcementLists:
            columns = announcement.find_all("td")

            if len(columns) < 2:
                continue

            title_el = columns[1]
            title = title_el.get_text(strip=True)

            date_el = columns[3]
            link_el = columns[4].find("a")

            
            if not link_el or not link_el.has_attr("href"):
                continue

            link = urljoin(url, link_el["href"]) 
            date = date_el.get_text(strip=True)
            prased_date = datetime.strptime(date, "%d-%m-%Y").date()
            current_date = datetime.now(ZoneInfo("Asia/Kolkata")).date().strftime("%d-%m-%Y")

            if prased_date == current_date:
                results.append({
                    "title": title, 
                    "pdf_link": link, 
                    "date": date,
                    "state": "Haryana"
                })
            
        return results

    except Exception as e:
        print(f"scrape_website error: {type(e).__name__}: {e}")
        return []