from selenium import webdriver
import os
import shutil


def Get_Chrome_Options():
    """Create Chrome options with stability and performance settings."""

    options = webdriver.ChromeOptions()

    is_ci = os.getenv('GITHUB_ACTIONS') == 'true'

    # Detect installed browser automatically
    chrome_paths = [
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ]

    chrome_binary = next(
        (path for path in chrome_paths if path),
        None
    )

    if chrome_binary:
        options.binary_location = chrome_binary
        print(f"Using browser: {chrome_binary}")
    else:
        print("WARNING: Chrome/Chromium binary not found.")

    # Headless configuration
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')

    # Stability
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-software-rasterizer')
    options.add_argument('--disable-background-networking')
    options.add_argument('--disable-background-timer-throttling')
    options.add_argument('--disable-backgrounding-occluded-windows')
    options.add_argument('--disable-renderer-backgrounding')
    options.add_argument('--disable-breakpad')
    options.add_argument('--disable-crash-reporter')
    options.add_argument('--disable-hang-monitor')
    options.add_argument('--disable-prompt-on-repost')

    # Network settings
    options.add_argument('--ignore-certificate-errors')

    if is_ci:
        options.add_argument('--dns-prefetch-disable')

    # Cache
    options.add_argument('--disk-cache-size=0')
    options.add_argument('--aggressive-cache-discard')

    # User agent
    options.add_argument(
        '--user-agent=Mozilla/5.0 (X11; Linux x86_64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/142.0.0.0 Safari/537.36'
    )

    # Preferences
    prefs = {
        'profile.default_content_setting_values': {
            'images': 2,
            'plugins': 2,
            'popups': 2,
            'geolocation': 2,
            'notifications': 2,
            'media_stream': 2,
        }
    }

    options.add_experimental_option('prefs', prefs)

    return options
