from config import SOUTH_INDIA
from .utils.Announcements import scrape_website as scrape_announcements

async def GetAndhrapradeshAnnoucements():
    try :
        announcements = await scrape_announcements(SOUTH_INDIA["AndhraPradesh"][0])
        return [*announcements]
    except Exception as e :
        print("Error in GetAndhrapradeshAnnoucements",e)
        return []