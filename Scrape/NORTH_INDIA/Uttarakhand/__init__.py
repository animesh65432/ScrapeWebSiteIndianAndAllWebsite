from .utils.PressRelease import scrape_website as scrape_press_release
from .utils.RecuritmentNotification import scrape_website as scrape_recuritment_notification
from .utils.Recuritment import scrape_website as scrape_recuritment
from config import NORTH_INDIA

async def GetUttarakhandAnnouncements():
    try :
        press_release = await scrape_press_release(NORTH_INDIA["Uttarakhand"][0])
        RecuritmentNotification = await scrape_recuritment_notification(NORTH_INDIA["Uttarakhand"][1])
        recuritment = await scrape_recuritment(NORTH_INDIA["Uttarakhand"][2])
        return [*press_release, *RecuritmentNotification, *recuritment]
    except Exception as e :
        print("GetUttarakhandAnnouncements",e)
        return []