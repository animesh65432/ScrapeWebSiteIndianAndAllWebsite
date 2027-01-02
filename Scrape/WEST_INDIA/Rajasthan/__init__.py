from .utils.pressrelease import scrape_website
from config import WEST_INDIA

async def GetRajasthanAnnoucements():
    try:
        print("Scraping Rajasthan Announcements...")
        return await scrape_website(WEST_INDIA["Rajasthan"][0])
    except Exception as e:
        print(f"Error in GetRajasthanAnnoucements: {e}")
        return []