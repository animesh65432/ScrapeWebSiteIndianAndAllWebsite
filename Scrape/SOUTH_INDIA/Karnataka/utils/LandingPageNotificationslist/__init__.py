from datetime import datetime
import traceback
from urllib.parse import urljoin

from utils.load_with_retry import load_with_retry
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup

from config.create_driver import create_driver

import asyncio


async def scrape_website(url: str):
    driver = None

    try:
        driver = await create_driver()

        if not await load_with_retry(
            driver,
            url,
            html_element="table",
            part="south_india",
            retries=3,
            delay=3
        ):
            print("❌ Page failed to load after 3 retries")
            return []

        loop = asyncio.get_event_loop()

        html = await loop.run_in_executor(
            None,
            lambda: driver.page_source
        )

        soup = BeautifulSoup(html, "html.parser")

        table = soup.find("table")

        if not table:
            print("❌ No table found on the webpage")
            return []

        tbody = table.find("tbody")

        if tbody:
            announcement_rows = tbody.find_all("tr")
        else:
            announcement_rows = table.find_all("tr")

        if not announcement_rows:
            print("⚠️ No announcement rows found")
            return []

    
        announcements = []

        for index, row in enumerate(announcement_rows, start=1):

            try:
                columns = row.find_all("td", recursive=False)

                if len(columns) < 2:
                    print(f"⚠️ Skipping invalid row {index}")
                    continue

                title = columns[1].get_text(" ", strip=True)

                if not title:
                    print(f"⚠️ Empty title in row {index}")
                    continue

                link_tag = row.find("a", href=True)

                if not link_tag:
                    print(f"⚠️ Missing link for announcement: {title}")
                    announcement_url = None
                else:
                    announcement_url = urljoin(
                        url,
                        link_tag["href"]
                    )


                date_el = columns[3]

                if date_el is None :
                    print("date_el is None")

                date = date_el.getText(strip=True)
                parsed_date = datetime.strptime(date, "%d/%m/%Y").date()
                today = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y-%m-%d")

                if parsed_date == today :
                    announcement = {
                        "title": title,
                        "pdf_link": announcement_url,
                    }
                    
                    announcements.append(announcement)

            except Exception as e:
                print(f"⚠️ Error processing row {index}: {e}")
                traceback.print_exc()
                continue

        print(
            f"\n✅ Karnataka announcements collected: "
            f"{len(announcements)}"
        )

        return announcements

    except Exception as e:
        print(f"❌ Error scraping website: {e}")
        traceback.print_exc()
        return []
