from .utils.press import scrape_website
from config import NORTHEAST_INDIA

async def GetAssamAnnoucements():
    try :
        return await scrape_website(NORTHEAST_INDIA["Assam"])
    except Exception as e:
        print("error in  Assam Announcements",e)
        return []