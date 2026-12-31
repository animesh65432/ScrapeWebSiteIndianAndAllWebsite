from datetime import datetime
from zoneinfo import ZoneInfo
import traceback
import asyncio

from urllib.parse import urljoin
from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from bs4 import BeautifulSoup
from config.safe_quit import safe_quit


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

        print("Loading URL:", url)

        loop = asyncio.get_event_loop()

        html = await loop.run_in_executor(
            None,
            lambda: driver.page_source
        )

        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, "html.parser")

        table = soup.find("table")

        if not table:
            print("❌ Announcement table not found")
            return []

        announcements_lists = table.find_all("tr")

        announcements = []

        today = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).date()

        for item in announcements_lists:

            columns = item.find_all("td")

            if len(columns) < 4:
                continue

            date_el = columns[1]
            title_el = columns[2]
            link_el = columns[3]

            date_str = date_el.get_text(strip=True)

            try:
                announcement_date = datetime.strptime(
                    date_str, "%d/%m/%Y"
                ).date()

            except ValueError:
                continue

            # Only today's announcements
            if announcement_date != today:
                continue

            title = title_el.get_text(" ", strip=True)

            link_tag = link_el.find("a", href=True)

            pdf_url = ""

            if link_tag:
                pdf_url = urljoin(url, link_tag["href"])

            announcements.append({
                "title": title,
                "pdf_url": pdf_url
            })

        print(
            f"✅ TamilNadu: {announcements} "
            "announcements collected for today"
        )

        return announcements

    except Exception as e:
        print("❌ scrape_website error in TamilNadu utils:", e)
        traceback.print_exc()
        return []

    finally:
        if driver:
            await safe_quit(driver=driver)
