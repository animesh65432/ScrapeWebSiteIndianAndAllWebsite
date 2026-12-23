from config import NORTH_INDIA
from .utils.press import scrape_website as scrape_press
from .utils.recruitment import scrape_website as scrape_recruitment

async def GetChandigrahAnnoucements():
    try :
        press_results = await scrape_press(NORTH_INDIA["Chandigarh"][0])
        recruitment_results = await scrape_recruitment(NORTH_INDIA["Chandigarh"][1])
        return [*press_results,*recruitment_results]
    except Exception as e :
        print("Error in GetChandigarhAnnoucements",e)
        return []