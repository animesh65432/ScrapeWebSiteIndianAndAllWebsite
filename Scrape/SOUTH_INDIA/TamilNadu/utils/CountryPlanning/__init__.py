from datetime import datetime
import re
from zoneinfo import ZoneInfo
from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from bs4 import BeautifulSoup
from config.safe_quit import safe_quit
import asyncio


async def scrape_website(url):
    driver = None

    try:
        driver = await create_driver()

        if await load_with_retry(
            driver,
            url,
            html_element="table",
            part="south_india",
            retries=3,
            delay=3
        ) is False:

            print("❌ Page failed to load after 3 retries")
            return []

        loop = asyncio.get_event_loop()

        html = await loop.run_in_executor(
            None,
            lambda: driver.page_source
        )

        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, "html.parser")

        announcementsLists = soup.find("table").find("tbody").find_all("tr")

        announcements = []

        for announcement in announcementsLists:
            announcement_row = announcement.find_all("td")

            if len(announcement_row) < 3:
                print("❌ Unexpected row structure, skipping:", announcement_row)
                continue

            title_el = announcement_row[2]
            title = title_el.get_text(strip=True)
            link_el = announcement_row[3]
            link = link_el.find("a")["href"] if link_el.find("a") else None
            date_el = announcement_row[1]
            date_txt = date_el.get_text(strip=True)
            match = re.search(r'\b\d{2}-\d{2}-\d{4}\b', date_txt)
            date = match.group() if match else None

            if date is None or link is None or title is None:
                continue

            parsed_date = datetime.strptime(date, "%d-%m-%Y").date()
            today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

            if parsed_date == today :
                announcements.append({
                    "title": title,
                    "pdf_link": link,
                })

        return announcements

    except Exception as e:

        print(
            "scrape_website error in TamilNadu utils:",
            e
        )

        import traceback
        traceback.print_exc()

        return []