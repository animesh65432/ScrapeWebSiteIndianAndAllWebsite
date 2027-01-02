from .utils.recruitment import scrape_website as scrape_recruitment_website
from .utils.announcements import scrape_website as scrape_announcements_website
from config import WEST_INDIA

async def GetGoaAnnoucements():
    try:
        recruitments = await scrape_recruitment_website(WEST_INDIA["Goa"][0])
        announcements = await scrape_announcements_website(WEST_INDIA["Goa"][1])
        return [*recruitments, *announcements]
    except Exception as e :
        print("Error in scrape_Goa_Annoucements",e)
        return []
