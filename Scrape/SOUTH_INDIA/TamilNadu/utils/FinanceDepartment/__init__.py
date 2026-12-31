from datetime import datetime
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
            html_element="div",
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

        announcements = []

        # Find announcement container safely
        event_table = soup.find("div", class_="event-table")

        if event_table is None:
            print("❌ event-table not found")

            print("Page title:", soup.title.get_text(strip=True) if soup.title else "No title")

            print("HTML preview:", soup.prettify()[:2000])

            return []

        announcementsLists = event_table.find_all(
            "div",
            class_="row go-list"
        )

        
        today = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).date()

        for announcement in announcementsLists:

            title_el = announcement.select_one(
                ".event-detail"
            )

            link_el = announcement.select_one(
                ".event-name a"
            )

            # Correct date selector
            date_el = announcement.select_one(
                ".Calendar center b"
            )

            if not title_el or not link_el or not date_el:
                continue

            title = title_el.get_text(" ", strip=True)

            link = link_el.get("href")

            date_str = date_el.get_text(strip=True)

            try:
                date = datetime.strptime(
                    date_str,
                    "%d-%m-%Y"
                ).date()

            except ValueError:
                print("Invalid date:", date_str)
                continue

            if date == today:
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

    finally:

        if driver is not None:
            await safe_quit(driver=driver)
