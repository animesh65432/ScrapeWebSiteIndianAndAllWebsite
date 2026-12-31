from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from bs4 import BeautifulSoup
from datetime import datetime
from urllib.parse import urljoin, quote
import asyncio
import re

TRAILING_BRACKET = re.compile(r"\s*\[([^\[\]]*)\]\s*\.?$")
DATE = re.compile(r"\d{1,2}\.\d{1,2}\.\d{4}")


def parse_date(text: str):
    match = DATE.search(text)
    if not match:
        return None
    try:
        return datetime.strptime(match.group(), "%d.%m.%Y").date().isoformat()
    except ValueError:  
        return None


def parse_notices(html: str, base_url: str):
    soup = BeautifulSoup(html, "html.parser")
    notices, seen = [], set()

    for link in soup.select("#NewsDiv a[href]"):
        text = " ".join(link.get_text().split())
        text = re.sub(r"\s+([,;])", r"\1", text)

        # Some hrefs contain spaces, so encode them
        href = quote(link["href"].strip(), safe="/:?&=%#@()'")
        full_url = urljoin(base_url, href)

        if not text or full_url in seen:
            continue
        seen.add(full_url)

        date = None
        bracket = TRAILING_BRACKET.search(text)
        if bracket:
            date = parse_date(bracket.group(1))
            if date:
                text = text[:bracket.start()].strip()

        today = datetime.now().date()

        if today != date :
            continue

        notices.append({
            "title": text, 
            "pdf_url": full_url
        })

    print(f"✅ Found {len(notices)} notices")

    return notices


async def scrape_website(url: str):
    driver = None
    loop = asyncio.get_running_loop()
    try:
        driver = await create_driver()
        loaded = await load_with_retry(
            driver, url, html_element="div",
            part="south_india", retries=3, delay=3,
        )
        if loaded is False:
            print("❌ Page failed to load after 3 retries")
            return []

        html, base_url = await loop.run_in_executor(
            None, lambda: (driver.page_source, driver.current_url)
        )

        notices = parse_notices(html, base_url)

        if not notices:
            print("⚠️ No notices found: check that the URL has #NewsDiv")
        return notices

    except Exception as e:
        print(f"An error occurred: {e}")
        return []

    finally:
        if driver is not None:
            await loop.run_in_executor(None, driver.quit)