from .utils import scapre_website
from config import NORTHEAST_INDIA

async def GetmeghalayaAnnoucements():
    try :
        return []
    except Exception as e:
        print(f"GetmeghalayaAnnoucements error occurred: {str(e)}")
        return []