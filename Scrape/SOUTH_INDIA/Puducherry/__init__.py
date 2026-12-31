from .utils.notification import scrape_website as scrape_notification_website
from .utils.recruitment import scrape_website as scrape_recruitment_website
from .utils.DepartmentAdministrative import scrape_website as scrape_department_administrative_website
from config import SOUTH_INDIA

async def GetPuducherryAnnoucements():
    try :
        Notification = await scrape_notification_website(SOUTH_INDIA["Puducherry"][0])
        Recuitments = await scrape_recruitment_website(SOUTH_INDIA["Puducherry"][1])
        Department_Personnel_Administrative = await scrape_department_administrative_website(SOUTH_INDIA["Puducherry"][2])
        return [*Notification, *Recuitments,*Department_Personnel_Administrative]
    except Exception as e:
        print(f"GetPuducherryAnnoucements error occurred: {str(e)}")
        return []