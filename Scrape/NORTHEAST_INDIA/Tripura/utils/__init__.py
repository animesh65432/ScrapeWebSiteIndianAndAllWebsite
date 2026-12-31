from bs4 import BeautifulSoup
from datetime import datetime
from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
import re
from config.safe_quit import safe_quit
import asyncio

async def scrape_website(url: str):
    driver = None
    try:
        driver = await create_driver()
        
        if not await load_with_retry(driver, url,html_element="div",part="northeast_india",retries=3, delay=3):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []
        
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        soup = BeautifulSoup(html, "html.parser")

        await safe_quit(driver=driver)

        driver = None

        print("html",soup.prettify())

        announcements = []

        return announcements

    except Exception as e:
        print(f"scrape_website error occurred: {str(e)}")
        await safe_quit(driver=driver)
        return []
