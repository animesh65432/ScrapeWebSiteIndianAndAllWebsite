from config import NORTH_INDIA
from .utils import scarpe_website

async def GetUttarPradeshAnnoucements():
    try :
        press = await scarpe_website(NORTH_INDIA["UttarPradesh"][0])
        return [*press]
    except Exception as e :
        print("GetUttarPradeshAnnoucements",e)
        return []