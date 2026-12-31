from .utils.news import scarp_website 
from config import NORTHEAST_INDIA

async def GetNagalandAnnoucements():
    try :
        print("Scraping Nagaland Announcements...")
        news = await scarp_website(NORTHEAST_INDIA["Nagaland"][0])
        return [*news]
    except Exception as e:
        print(f"GetNagalandAnnoucements error occurred: {str(e)}")
        return []