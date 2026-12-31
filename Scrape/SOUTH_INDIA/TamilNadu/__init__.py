from config import SOUTH_INDIA
from .utils.pressRealse import scrape_website as scrape_pressRealse
from .utils.FinanceDepartment import scrape_website as scrape_FinanceDepartment
from .utils.TnpscPressRelease import scrape_website as scrape_TnpscPressRelease
from .utils.CountryPlanning import scrape_website as scrape_CountryPlanning


async def GetallTamilNaduAnnoucements():
    try :
        pressRealse = await scrape_pressRealse(SOUTH_INDIA["TamilNadu"][0])
        FinanceDepartment = await scrape_FinanceDepartment(SOUTH_INDIA["TamilNadu"][1])
        TnpscPressRelease = await scrape_TnpscPressRelease(SOUTH_INDIA["TamilNadu"][2])
        CountryPlanning = await scrape_CountryPlanning(SOUTH_INDIA["TamilNadu"][3])
        return [*pressRealse, *FinanceDepartment, *TnpscPressRelease, *CountryPlanning]
    except Exception as e :
        print("GetallTamilNaduAnnoucements",e)
        return []