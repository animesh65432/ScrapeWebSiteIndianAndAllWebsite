from config import NORTH_INDIA
from .utils.circulars import scrape_website as scrape_circulars
from .utils.orders import scrape_website as scrape_orders
from .utils.notifications import scrape_website as scrape_notifications

async def GetJammuandKashmirAnnoucements():
    try:
        orders = await scrape_orders(NORTH_INDIA["JammuAndKashmir"][0],"https://home.jk.gov.in/")
        notifications = await scrape_notifications(NORTH_INDIA["JammuAndKashmir"][1],"https://home.jk.gov.in/")
        circulars = await scrape_circulars(NORTH_INDIA["JammuAndKashmir"][2],"https://home.jk.gov.in/")
        return [*orders, *notifications, *circulars]
    except Exception as e :
        print("Error in GetJammuandKashmirAnnoucements",e)
        return []