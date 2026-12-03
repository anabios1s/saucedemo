import os

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")

TIMEOUT = 10

DEFAULT_BROWSER = os.getenv("BROWSER", "chrome")
SUPPORTED_BROWSERS = ("chrome", "firefox")
DEFAULT_HEADLESS = False

WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080