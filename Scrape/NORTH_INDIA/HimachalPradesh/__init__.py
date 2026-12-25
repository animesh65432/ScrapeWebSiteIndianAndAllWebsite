from .utils.press import scrape_website as press_scraping_website
from config import NORTH_INDIA

async def GetHimachalPradeshAnnoucements():
    try:
        press_annocuments = await press_scraping_website(NORTH_INDIA["HimachalPradesh"][0])
        return [*press_annocuments]
    except Exception as e : 
        print("Erro in GetHimachalPradesh",e)
        return []