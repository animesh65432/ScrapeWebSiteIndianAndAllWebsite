from config import CENTRAL_INDIA
from .utils import scrape_website

async def GetAllMadhyaPradeshAnnoucements():
    try :
        return await scrape_website(CENTRAL_INDIA["MadhyaPradesh"][0])
    except Exception as e :
        print("GetAllMadhyaPradeshAnnoucements errors ",e)
        return []