from zoneinfo import ZoneInfo
from config.create_driver import create_driver
from bs4 import BeautifulSoup
import re
from datetime import datetime
from utils.load_with_retry import load_with_retry
from config.safe_quit import safe_quit
import asyncio

async def scrape_website(url: str) -> dict:
    driver = None
    try:
        driver = await create_driver()
       
        html = driver.page_source


        if not await load_with_retry(driver, url,html_element="table",part="east_India" ,retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []
        
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, "html.parser")

        annoucementLists = soup.find("table",id="DataTables_Table_0").find("tbody").find_all("tr")

        announcements = []

        for annoucement in annoucementLists:
            annoucement_row = annoucement.find_all("td")
            date = annoucement_row[2].get_text(strip=True)
            title = annoucement_row[3].get_text(strip=True)
            link_el = annoucement_row[5].find("a",href=True)

            if link_el:
                link = link_el["href"]
            else:
                link = None

            if link is None :
                continue

            today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

            try:
                date_obj = datetime.strptime(date, "%d/%m/%Y").date()
            except ValueError:
                print(f"❌ Invalid date format: {date}")
                continue

            if date_obj == today :
                announcements.append({
                    "title": title,
                    "pdf_link": link,
                    "state": "WestBengal"
                })

        return announcements

    except Exception as e:
        print(f"scrape_website error: {e}")
        await safe_quit(driver=driver)
        return []
