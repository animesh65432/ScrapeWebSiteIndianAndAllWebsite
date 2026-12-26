from zoneinfo import ZoneInfo

from config.create_driver import create_driver
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from datetime import datetime
from utils.load_with_retry import load_with_retry
from config.safe_quit import safe_quit
import asyncio

async def scrape_website(url: str,base_url:str) -> list:
    driver = None

    try:
        driver = await create_driver()

        if not await load_with_retry(driver, url, html_element="table", part="east_India" ,retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []
        
        # Wait for table to load
        await asyncio.sleep(3)

        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None
        
        soup = BeautifulSoup(html, "html.parser")

        annoucementLists = soup.find("table").find("tbody").find_all("tr")
        print("row",annoucementLists[0])

        notices = []

        for annoucement in annoucementLists :
            row = annoucement.find_all("td")
            title_el = row[1]
            date_el =  row[2]
            link_el = row[4].find("a")

            title =title_el.get_text(strip=True)
            date = date_el.get_text(strip=True)
            link = link_el.get("href")
            url = urljoin(base_url, link)

            parsed_date = datetime.strptime(date, "%d %B, %Y").date()
            today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

            if parsed_date == today :
                notices.push({
                    "title":title,
                    "pdf_link":url,
                    "state" :"Jharkhand"
                })


        return notices

    except Exception as e:
        print(f"Error: {e}")

        await safe_quit(driver=driver)

        return []

