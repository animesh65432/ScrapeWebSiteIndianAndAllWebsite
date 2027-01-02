from config import WEST_INDIA
from .utils.announcements import scrape_Website as scrape_announcements

async def GetAllMaharashtraAnnoucements():
    try :
        print("Scraping Maharashtra Announcements...")
        announcements = await scrape_announcements(WEST_INDIA["Maharashtra"][0])
        return [*announcements]
    except Exception as e :
        print("GetAllMaharashtraAnnoucements",e)
        return []