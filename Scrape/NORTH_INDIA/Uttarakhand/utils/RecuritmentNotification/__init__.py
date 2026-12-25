from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from bs4 import BeautifulSoup
from datetime import datetime
from config.safe_quit import safe_quit
import asyncio


async def scrape_website(url):
    driver = None
    try:
        driver = await create_driver()

        if not await load_with_retry(
            driver,
            url,
            html_element="div.equal-height",
            part="north_India",
            retries=3,
            delay=3
        ):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            driver = None
            return []

        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        soup = BeautifulSoup(html, 'html.parser')

        await safe_quit(driver=driver)
        driver = None

        announcementsLists = soup.find("table").find("tbody").find_all("tr")

        announcements = []

        today = datetime.today().date()

        for announcement in announcementsLists:
            row = announcement.find_all("td")

            if len(row) < 3:
                continue

            title = row[0].get_text(" ", strip=True)
            date_text = row[1].get_text(" ", strip=True)

            try:
                announcement_date = datetime.strptime(
                    date_text, "%d/%m/%Y"
                ).date()
            except ValueError:
                continue

            if announcement_date == today:

                link = row[2].find("a", href=True)
                pdf_url = link["href"] if link else None

                announcements.append({
                    "title": title,
                    "date": date_text,
                    "pdf_url": pdf_url,
                    "state": "Uttarakhand",
                })

        return announcements

    except Exception as e:
        print("scrape_website error:", e)
        await safe_quit(driver=driver)
        driver = None
        return []
