from zoneinfo import ZoneInfo

from config.create_driver import create_driver
from bs4 import BeautifulSoup
from datetime import datetime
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
        results = []

        for row in rows:
            cols = row.find_all("td")
            if len(cols) < 3:
                continue

            title_el = cols[1]
            link_tag = title_el.find("a")
            date_str = cols[3].get_text(strip=True)
            title = title_el.get_text(strip=True) 

            if date_str == "--":
                continue

            scraped_date = datetime.strptime(date_str, "%d/%m/%Y").date()
            current_date = datetime.now(ZoneInfo("Asia/Kolkata")).date()

            if link_tag:
                link = link_tag.get_text(strip=True)

            try:
                date_obj = datetime.strptime(date_str, "%d-%m-%Y")
                formatted_date = date_obj.strftime("%Y-%m-%d")
            except ValueError:
                formatted_date = None

                
            if scraped_date != current_date:
                continue

            results.append({
                "date": formatted_date,
                "pdf_link": link,
                "title": title,
                "state": "Chandigarh",
            })
        
        return results
    except Exception as e:
        print("Scraping Error:", str(e))
        if driver:
            await safe_quit(driver=driver)
        return []