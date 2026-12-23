from config.create_driver import create_driver
from bs4 import BeautifulSoup
from utils.load_with_retry import load_with_retry
from config.safe_quit import safe_quit
import asyncio

async def scrape_website(url: str):
    driver = None
    try:
        driver = await create_driver()

        if not await load_with_retry(driver, url, html_element="table", part="north_India", retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            driver = None
            return []
    
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)
        await safe_quit(driver=driver)
        driver = None
        soup = BeautifulSoup(html, "html.parser")

        annocumentscontainer = soup.find("table").find("tbody").find_all("tr")
        results = []

        for row in annocumentscontainer:
            cols = row.find_all("td")

            title_el = cols[1]
            title  = title_el.get_text(strip="True")
            date_el = cols[2]
            date = date_el.get_text(strip="True")

            print("link_el",title_el)

            if len(cols) < 3:
                continue

            results.append({
                "state": "Chandigarh"
            })

        return results
    except Exception as e:
        print("Scraping Error:", str(e))
        if driver:
            await safe_quit(driver=driver)
        return []