from .utils.newsandannoucements import scrape_website as ScrapeNewsandannoucements
from .utils.examinationNotification import scrape_website as ScrapeExaminationNotification
from config import SOUTH_INDIA

async def GetKeralaGovtAnnoucements():
    try :
        print("Scraping Kerala Announcements...")
        Newsandannoucements = await ScrapeNewsandannoucements(SOUTH_INDIA["Kerala"][0])
        ExaminationNotification = await ScrapeExaminationNotification(SOUTH_INDIA["Kerala"][1])
        return [*ExaminationNotification,*Newsandannoucements]
    except Exception as e : 
        print("GetKeralaGovtAnnoucements",e)
        return []
