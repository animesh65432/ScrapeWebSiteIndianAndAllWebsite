import asyncio
from urllib.parse import urljoin
from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from bs4 import BeautifulSoup
from datetime import datetime


def parse_date(item):
    date_el = item.select_one(".views-field-field-important-notice-date .date-display-single")
    if not date_el:
        return None

    try:
        if date_el.get("content"):
            return datetime.fromisoformat(date_el["content"]).date()
        return datetime.strptime(date_el.get_text(strip=True), "%d-%m-%Y").date()  # site uses dashes
    except ValueError:
        return None


def parse_announcements(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    today = datetime.now().date()
    announcements = []

    items = soup.select("div.view-content li.views-row")
    print(f"✅ Puducherry: Found {len(items)} rows")

    for item in items:
        date = parse_date(item)

        if date != today:
            continue

        title_el = item.select_one(".views-field-title .field-content")
        if not title_el:
            continue

        link_el = item.select_one(".views-field-field-upload-pdf a[href]")

        announcements.append({
            "title": " ".join(title_el.get_text().split()),
            "pdf_link": urljoin(base_url, link_el["href"]) if link_el else None,
            "date": date.isoformat() if date else None,
        })

    return announcements

async def scrape_website(url: str):
    driver = None
    try:
        driver = await create_driver()

        loaded = await load_with_retry(
            driver, url, html_element=".view-content",
            part="south_india", retries=3, delay=3,
        )
        if loaded is False:
            print("❌ Page failed to load after 3 retries")
            return []

        loop = asyncio.get_running_loop()
        
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        return parse_announcements(html, url)
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
