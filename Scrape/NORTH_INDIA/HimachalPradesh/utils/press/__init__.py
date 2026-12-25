import asyncio
from datetime import datetime
from urllib.parse import urljoin
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
from .scrape_content import scrape_content
from utils.fetch_page import fetch_page

def parse_list(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    rows = soup.select("li.modren")

    if not rows:
        print(f"⚠️ no li.modren items found, the page layout may have changed")

    items = []
    for li in rows:
        try:
            a_tag = li.find("a", href=True)
            spans = li.find_all("span")
            if not a_tag or len(spans) < 2:
                continue

            title = spans[0].get_text(strip=True)
            date_str = spans[-1].get_text(strip=True)
            date_obj = datetime.strptime(date_str, "%d/%m/%Y").date()

            if title and date_obj == today:
                items.append({
                    "title": title, 
                    "link": urljoin(base_url, a_tag["href"]),
                    "date": date_obj.isoformat(),
                    "state": "HimachalPradesh"
                })
        except ValueError as e:
            print(f"Skipping item with a bad date: {e}")

    return items


async def scrape_website(url):
    response = await asyncio.to_thread(fetch_page, url)
    if response is None:
        print(f"❌  page failed to load")
        return []

    announcements = parse_list(response.content, response.url)

    for announcement in announcements:
        content = await scrape_content(announcement["link"])
        announcements[announcements.index(announcement)]["content"] = content

    print(f"✅  HimachalPradesh: Added {announcements} announcements")
    return announcements