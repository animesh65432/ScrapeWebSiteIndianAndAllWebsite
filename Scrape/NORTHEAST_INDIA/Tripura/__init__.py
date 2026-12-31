from .utils import scrape_website
from config import NORTHEAST_INDIA

async def GetAllTripuraAnnoucements():
    try :
        print("Scraping Tripura Announcements...")
        press = await scrape_website(NORTHEAST_INDIA["Tripura"][0])
        return [*press]
    except Exception as e :
        print("GetAllTripuraAnnoucements",e)
        return []