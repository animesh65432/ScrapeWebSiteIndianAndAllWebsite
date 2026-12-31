from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from bs4 import BeautifulSoup
from datetime import datetime
from config.safe_quit import safe_quit
import asyncio

async def scrape_website(url: str):
    driver = None
    try:
        driver = await create_driver()
        
        if await load_with_retry(driver, url, html_element="div",part="south_india",retries=3, delay=3) is False:
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []
        
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        soup = BeautifulSoup(html, "html.parser")
        
        await safe_quit(driver=driver)
        driver = None

        announcementsLists = soup.find("table",class_="table table-striped").find("tbody").find_all("tr")

        announcements = []

        for announcement in announcementsLists:
            annoucement_row = announcement.find_all("td")
            date_el = annoucement_row[1]
            title_el = annoucement_row[2]
            link_el = annoucement_row[3].find("a")

            date_str = date_el.text.strip()
            title = title_el.text.strip()

            today = datetime.now().date()
            date_obj = datetime.strptime(date_str, "%d-%m-%Y").date()

            link = link_el is not None and link_el.get("href") or None

            if link is None:
                print(f"⚠️  No link found for announcement: {title}")
                continue

            if date_obj == today:
                announcements.append({
                    "date": date_str,
                    "title": title,
                    "pdf_link": link
                })

        return announcements

    except Exception as e:
        await safe_quit(driver=driver)
        print(f"scrape_website error occurred: {str(e)}")
        return []
