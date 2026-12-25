from .utils import scrape_website
from config import CENTRAL_INDIA

async def GetChhattisgarhAnnoucement():
    try :
        return await scrape_website(CENTRAL_INDIA["Chhattisgarh"][0])
    except Exception as e :
        print("GetChhattisgarhAnnoucement Error",e)
        return []