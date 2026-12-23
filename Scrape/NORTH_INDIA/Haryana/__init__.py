from .utils import scrape_website
from .utils.news import scrape_website as scrape_news
from .utils.recuirment import scrape_website as scrape_recruitments
from config import NORTH_INDIA

async def GetHaryanaAnnoucements():
    try :
        # news = await scrape_news(NORTH_INDIA["Haryana"][0])
        recruitments = await scrape_recruitments(NORTH_INDIA["Haryana"][1])
        # return [*news]
        print("recruitments",recruitments)
        return []
    except Exception as e :
        print("Error GetHaryanaAnnoucements",e)
        return []