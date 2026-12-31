from .utils import scrape_website
from config import SOUTH_INDIA

async def GetAllTelanganaAnnoucements():
    try :
        return await scrape_website(SOUTH_INDIA["Telangana"][0])
    except Exception as e :
        print("GetAllTelanganaAnnoucements",e)
        return []