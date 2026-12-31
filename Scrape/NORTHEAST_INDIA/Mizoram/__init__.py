from .utils.press import scrape_website as scrape_press
from config import NORTHEAST_INDIA

async def GetMizoramAnnoucements():
    try :
        press = await scrape_press(NORTHEAST_INDIA["Mizoram"][0])
        return [*press]
    except Exception as e:
        print(f"GetMizoramAnnoucements error occurred: {str(e)}")
        return []