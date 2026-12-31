from config.create_driver import create_driver
from utils.load_with_retry import load_with_retry
from config.safe_quit import safe_quit
from bs4 import BeautifulSoup
from datetime import datetime
import asyncio

async def scapre_website(url:str):
    driver = None
    try:
        driver = await create_driver()

        print("loading",url)

        if not await load_with_retry(driver, url,html_element="div",part="northeast_india" ,retries=3, delay=3,):
            print("❌ Page failed to load after 3 retries")
            await safe_quit(driver=driver)
            return []
        
        loop = asyncio.get_event_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        await safe_quit(driver=driver)
        driver = None
        
        soup = BeautifulSoup(html, 'html.parser')

        annocementsLists = soup.find("div",class_="view-content").find("ul").find_all("li")

        for annoucement in annocementsLists :
            title_el = annoucement.find("span",class_="views-field views-field-title").find("a")
            title = title_el.get_text(strip=True)

            print("title",title )

        return []
    
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        await safe_quit(driver=driver)
        return []