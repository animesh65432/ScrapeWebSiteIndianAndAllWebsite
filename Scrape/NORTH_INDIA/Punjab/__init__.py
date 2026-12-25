from .utils.notifications import scrape_website as scrape_notifications
from .utils.recruitments import scrape_website as scrape_recruitments
from config import NORTH_INDIA

async def GetPunjabAnnoucements():
    try :
        notifications = await scrape_notifications(NORTH_INDIA["Punjab"][0])
        recruitments = await scrape_recruitments(NORTH_INDIA["Punjab"][1])
        return [*notifications, *recruitments]
    except Exception as e:
        print(f"GetPunjabAnnoucements error occurred: {str(e)}")
        return []