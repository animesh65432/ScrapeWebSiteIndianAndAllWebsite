from config import WEST_INDIA
from .utils.notifications import scrape_website as scrape_Notifications

async def GetGujaratAnnoucements():
    try :
        print("Scraping Gujarat Announcements...")
        Notifications = await scrape_Notifications(WEST_INDIA["Gujarat"][0])
        return [*Notifications]
    except Exception as e :
        print("Error GetGujaratAnnoucements",e)
        return []