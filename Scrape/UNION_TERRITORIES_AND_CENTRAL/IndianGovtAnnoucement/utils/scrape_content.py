import asyncio
import re

from bs4 import BeautifulSoup

from config.create_driver import create_driver
from config.safe_quit import safe_quit
from utils.load_with_retry import load_with_retry

CONTAINER_CLASS = "innner-page-main-about-us-content-right-part"


async def scrape_content(url: str):
    url = re.sub(r"PressReleaseDetail\.aspx", "PressReleasePage.aspx", url, flags=re.I)
    driver = None

    try:
        driver = await create_driver()

        if not await load_with_retry(driver, url, html_element="div", retries=3, delay=3):
            print(f"❌ Page failed to load after 3 retries: {url}")
            return None

        await asyncio.sleep(2)

        loop = asyncio.get_running_loop()
        html = await loop.run_in_executor(None, lambda: driver.page_source)

        soup = BeautifulSoup(html, "html.parser")
        container = soup.find("div", class_=CONTAINER_CLASS)

        if not container:
            print(f"Main container not found for {url}")
            return None

        return create_markdown(
            extract_ministry(container),
            extract_title(container),
            extract_subtitle(container),
            extract_datetime(container),
            extract_release_id(container),
            extract_images(container),
            extract_paragraphs(container),
        )

    except Exception as e:
        print("scrape_content error:", e)
        return None

    finally:
        # Runs on every exit path, so the driver is closed exactly once
        if driver:
            await safe_quit(driver=driver)


def clean_text(element):
    """Element text with whitespace normalised, without gluing words across tags."""
    if element is None:
        return ""
    for br in element.find_all("br"):
        br.replace_with(" ")
    text = re.sub(r"\s+", " ", element.get_text()).strip()
    return re.sub(r"\s+([,.;:!?।])", r"\1", text)


def extract_ministry(container):
    return clean_text(container.find("div", class_="MinistryNameSubhead"))


def extract_title(container):
    return clean_text(container.find("h2", id="Titleh2"))


def extract_subtitle(container):
    return clean_text(container.find("h3", id="Subtitleh3"))


def extract_datetime(container):
    text = clean_text(container.find("div", class_="ReleaseDateSubHeaddateTime"))
    match = re.search(r"(\d+\s+\w+\s+\d{4}\s+\d+:\d+\s*[AP]M)\s+by\s+(.+)", text)
    if match:
        return f"{match.group(1)} | {match.group(2)}"
    # Hindi format
    return text.replace("प्रविष्टि तिथि:", "").strip()


def extract_release_id(container):
    match = re.search(r"\d+", clean_text(container.find("span", id="ReleaseId")))
    return match.group() if match else ""


def is_centered(style):
    return bool(style) and "text-align:center" in style.replace(" ", "").lower()


def extract_images(container):
    images = []
    seen = set()

    for p in container.find_all("p", style=is_centered):
        for img in p.find_all("img"):
            src = img.get("src", "")
            lowered = src.lower()

            # Skip logo/header images and duplicates
            if any(skip in lowered for skip in ("azadi", "logo", "ph2021")):
                continue

            if src.startswith("http") and src not in seen:
                seen.add(src)
                images.append({"src": src, "alt": img.get("alt", "")})

    return images


def extract_paragraphs(container):
    paragraphs = []

    for p in container.find_all("p"):
        if (p.find_parent("center")
                or p.find_parent("blockquote")
                or p.find_parent(class_="twitter-tweet")):
            continue

        text = clean_text(p)

        # Empty (including image-only) paragraphs and section markers
        if not text or text == "***":
            continue

        # Short captions inside centred image paragraphs
        if p.find("img") and is_centered(p.get("style")) and len(text) < 10:
            continue

        # Author credits such as AB/CD/EF
        if re.fullmatch(r"[A-Z]{2}/[A-Z]{2}/[A-Z]{2}", text):
            continue

        # Release ID and visitor count footers
        lowered = text.lower()
        if any(marker in lowered for marker in
               ("रिलीज़ आईडी", "release id", "आगंतुक पटल", "visitor counter")):
            continue

        paragraphs.append(text)

    return paragraphs


def create_markdown(ministry, title, subtitle, date_time, release_id, images, paragraphs):
    md = []

    if ministry:
        md.append(f"**{ministry}**")
    if title:
        md.append(f"# {title}")
    if subtitle:
        md.append(f"## {subtitle}")

    meta = []
    if date_time:
        meta.append(f"**प्रकाशन तिथि:** {date_time}")
    if release_id:
        meta.append(f"**रिलीज़ आईडी:** {release_id}")
    if meta:
        md.append("  \n".join(meta))
        md.append("---")

    image_blocks = [
        f"![{img['alt'] or 'Press Release Image'}]({img['src']})" for img in images
    ]

    # First image after the 2nd paragraph, the rest at the end
    body = list(paragraphs)
    if image_blocks and len(body) >= 2:
        body.insert(2, image_blocks.pop(0))

    return "\n\n".join(md + body + image_blocks)