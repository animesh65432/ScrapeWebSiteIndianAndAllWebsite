from .utils.noticeboard import scrape_website
from .utils.announcementsOne import scrape_website as scrape_announcements_one
from .utils.announcementsSecond import scrape_website as scrape_announcements_second
from .utils.annoucementsThree  import scrape_website as scrape_announcements_three
from .utils.announcements_fourth import scrape_website as scrape_announcements_fourth
from .utils.annoucementsFifth import scrape_website as scrape_announcements_fifth
from .utils.annoucementsSixth import scrape_website as scrape_announcements_sixth
from config import NORTH_INDIA

async def GetDehliAnnoucements():
    try:
        # noticeboard = await scrape_website(NORTH_INDIA['Delhi'][0])
        # announcements_one = await scrape_announcements_one(NORTH_INDIA['Delhi'][1])
        # announcements_second = await scrape_announcements_second(NORTH_INDIA['Delhi'][2])
        # announcements_three = await scrape_announcements_three(NORTH_INDIA['Delhi'][3])
        # announcements_fourth = await scrape_announcements_fourth(NORTH_INDIA['Delhi'][4])
        # announcements_fifth = await scrape_announcements_fifth(NORTH_INDIA['Delhi'][5])
        announcements_sixth = await scrape_announcements_sixth(NORTH_INDIA['Delhi'][6])
        # return [*noticeboard, *announcements_one, *announcements_second, *announcements_three, *announcements_fourth, *announcements_fifth, *announcements_sixth]
        print("noticeboard",announcements_sixth)
        return []
    except Exception as e:
        print("Error in Dehli Scraping",e)
        return []