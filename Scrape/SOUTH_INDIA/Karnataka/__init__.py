from config import SOUTH_INDIA
from .utils.departmentalCirculars import scrape_website as scrape_departmental_circulars
from .utils.LandingPageNotificationslist import scrape_website as scrape_LandingPageNotifications

async def GetKarnatakaGovtAnnoucements():
    try :
        departmental_circulars = await scrape_departmental_circulars(SOUTH_INDIA["Karnataka"][0])
        Notifications = await scrape_LandingPageNotifications(SOUTH_INDIA["Karnataka"][1])
        return [*departmental_circulars,*Notifications]
    except Exception as e :
        print("Error in etKarnataka_Govt_Annoucements",e)
        return []