from config import EAST_INDIA
from .utils.pressRelease import scrape_website as scrape_PressRealse
from .utils.annoucements import scrape_website as scrape_Annoucements

async def GetBiharAnnoucements():
    try :
        press_realse = await scrape_PressRealse(EAST_INDIA["Bihar"][0])
        annoucements = await scrape_Annoucements(EAST_INDIA["Bihar"][1],"https://betastate.bihar.gov.in")
        return [*press_realse,*annoucements]
    except Exception as e :
        print("Error in GetBiharAnnoucements",e)
        return []