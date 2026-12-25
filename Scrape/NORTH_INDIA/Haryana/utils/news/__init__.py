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
        rows = soup.select("table tr")
        results = []

        for row in rows:
            cells = row.find_all("td")
            if len(cells) < 3:  
                continue

            date_str = cells[0].get_text(strip=True)
            title = " ".join(cells[1].get_text().split())
            link_el = cells[2].find("a", href=True)
            link = urljoin(url, link_el["href"]) if link_el else None

            try:
                date = datetime.strptime(date_str, "%d/%m/%y").date().isoformat()
            except ValueError:
                date = None

            check_date = datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()

            if date != check_date:
                continue

            results.append({
                "date": date,
                "title": title,
                "pdf_link": link,
                "state": "Haryana",
            })
            
        return results

    except Exception as e:
        print(f"scrape_website error: {type(e).__name__}: {e}")
        return []