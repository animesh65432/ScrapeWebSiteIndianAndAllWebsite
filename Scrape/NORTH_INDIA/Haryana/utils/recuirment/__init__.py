import asyncio
from datetime import datetime
from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
from config.create_driver import create_driver
from config.safe_quit import safe_quit
from utils.load_with_retry import load_with_retry

async def scrape_website(url):
    driver = None
    try:
        driver = await create_driver()
        if not await load_with_retry(
            driver, url, html_element="table", part="north_India", retries=3, delay=3
        ):
            print("❌ Page failed to load after 3 retries")
            return []

        loop = asyncio.get_running_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None

        soup = BeautifulSoup(html, "html.parser")
        annocumentList = soup.select("table tr")

        current_date = datetime.now().date()

        results = []

        for annoucement in annocumentList[1:]:
            announcement_row = annoucement.find_all("td")
            title_el = announcement_row[1].find("span")
            title = title_el.get_text(strip=True) 
            date_el = announcement_row[4].find("span")
            date_str = date_el.get_text(strip=True)

            pdf_link_el = announcement_row[5]

            pdf_link_el = announcement_row[5]
            pdf_link = pdf_link_el.find("a")["href"]
            current_date = datetime.now(ZoneInfo("Asia/Kolkata")).date()
            announcement_date = datetime.strptime(
                date_str, 
                "%d/%m/%Y"
            ).date()

            
            if announcement_date >= current_date:
                print("Valid announcement:", title)


            if announcement_date >= current_date:
                results.append({
                    "title": title,
                    "date": date_str,
                    "pdf_link": urljoin(url, pdf_link),
                    "state": "Haryana",
                })


        return results

    except Exception as e:
        print(f"scrape_website error: {type(e).__name__}: {e}")
        return []