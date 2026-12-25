import json

from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from bs4 import BeautifulSoup
from datetime import datetime
from config.safe_quit import safe_quit
import re
import asyncio

async def scrape_website(url):
    driver = None
    try :
        driver = await create_driver()

        if not await load_with_retry(driver, url,html_element="table",part="north_India" ,retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            driver = None
            return []
        
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)
        
        soup = BeautifulSoup(html, 'html.parser')

        await safe_quit(driver=driver)
        driver = None

        announcementsContainer  = soup.find("table",id="recruitments").find("tbody").find_all("tr")

        if not announcementsContainer :
            print("❌ No announcements container found")
            return []

        announcements = []

        for announcementrow in announcementsContainer :
            cols = announcementrow.find_all("td", recursive=False)

            if len(cols) < 7:
                continue

            title = cols[2].get_text(strip=True)

            try:
                title = json.loads(title)["meta_value"]
            except (ValueError, KeyError, TypeError):
                pass

            end_dates = [td.get_text(strip=True) for td in cols[4].select("table td")]
            pdfs = [a.get("href") for a in cols[5].select("a.download-file")]

            today = datetime.today().date()


            for end, pdf in zip(end_dates, pdfs):
                if end == today:
                    announcements.append({
                        "title": title,
                        "download_pdf_link": pdf,
                        "date" : today.strftime("%d-%m-%Y"),
                        "state" : "Uttarakhand"
                    })
    
        return announcements
    except Exception as e:
        print("scrape_website error:", e)
        await safe_quit(driver=driver)
        driver = None
        return []