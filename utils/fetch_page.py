import time
import requests

HEADERS = {"User-Agent": "Mozilla/5.0"}

def fetch_page(url, retries=3, delay=3):
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=HEADERS, timeout=30)
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            print(f"[Retry {attempt}/{retries}] {url}: {e}")
            if attempt < retries:
                time.sleep(delay * attempt)
    return None