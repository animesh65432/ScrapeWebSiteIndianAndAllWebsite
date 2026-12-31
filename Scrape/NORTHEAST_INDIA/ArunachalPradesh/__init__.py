from config import NORTHEAST_INDIA
from .utils.press import scrape_website as scrape_press

async def GetArunachalPradeshAnnoucements():
    try :
        press = await scrape_press(NORTHEAST_INDIA["ArunachalPradesh"][0])
        print("ArunachalPradesh_Annoucements",press)
        return [*press]
    except Exception as e :
        print("ArunachalPradesh_Annoucements Eroor",e)
        return []
        
    