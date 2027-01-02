import traceback
import datetime
from bs4 import BeautifulSoup
from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from urllib.parse import urljoin
from datetime import datetime
from  config.safe_quit import safe_quit
import asyncio

async def scrape_website(url):
    driver = None
    try:
        driver = await create_driver()

        if not await load_with_retry(driver, url,html_element="table" ,retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []
        

        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, "html.parser")

        announcements = []

        announcements_Lists = soup.find("table").find("tbody").find_all("tr")

        print("announcements_Lists",announcements_Lists[0])

        for announcement in announcements_Lists[1:]:
            announcement_row = announcement.findAll("td")
            title_el = announcement_row[0].find("strong")

            if not announcement_row:
                continue
            
            if title_el:
                title = title_el.get_text(strip=True)
            else:
                title = announcement_row[0].get_text(" ", strip=True)
 
            link_el = announcement_row[4].find("a")
            link = link_el["href"] if link_el else None

            date_el = announcement_row[2]
            date = date_el.get_text(strip=True) if date_el else None

            prased_date = datetime.strptime(date, "%d/%m/%Y").strftime("%Y-%m-%d") if date else None
            today = datetime.now().date()

            
            if title and link and prased_date and prased_date == today:
                announcements.append({
                    "title": title,
                    "pdf_link":  link,
                })

        return announcements

    except Exception as e:
        print(f"Scraping Error: {e}")
        traceback.print_exc()
        await safe_quit(driver=driver)

        return []