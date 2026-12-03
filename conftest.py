import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support.ui import WebDriverWait
from models.user import User
import allure
from selenium.common.exceptions import WebDriverException

from pages.login_page import LoginPage

from config.settings import (
    DEFAULT_BROWSER,
    SUPPORTED_BROWSERS,
    DEFAULT_HEADLESS,
    TIMEOUT,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
)

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=DEFAULT_BROWSER,
        choices=SUPPORTED_BROWSERS,
        help="Браузер для запуска тестов: chrome или firefox",
    )

    parser.addoption(
        "--headless",
        action="store_true",
        default=DEFAULT_HEADLESS,
        help="Запустить браузер без графического окна",
    )


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, TIMEOUT)


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = ChromeOptions()

        chrome_prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        }

        options.add_experimental_option("prefs", chrome_prefs)
        options.add_argument("--incognito")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-infobars")

        if headless:
            options.add_argument("--headless=new")

        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()

        if headless:
            options.add_argument("-headless")

        driver = webdriver.Firefox(options=options)

    else:
        raise pytest.UsageError(
            f"Неподдерживаемый браузер: {browser}. "
            f"Допустимые значения: {SUPPORTED_BROWSERS}"
        )

    try:
        if headless:
            driver.set_window_size(WINDOW_WIDTH, WINDOW_HEIGHT)
        else:
            driver.maximize_window()

        yield driver

    finally:
        driver.quit()


# Фикстура авторизованного пользователя
@pytest.fixture
def inventory_page(driver):
    user = User("standard_user", "secret_sauce")

    return (
        LoginPage(driver)
        .open()
        .login_successfully(user)
    )


# Фикстура для перехода к оформлению заказа
@pytest.fixture
def checkout_page(inventory_page):
    return (
        inventory_page
        .add_product_to_cart("Sauce Labs Backpack")
        .open_cart()
        .checkout()
    )

# Создание скриншота при падении теста
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.failed and report.when in ("setup", "call"):


        driver = item.funcargs.get("driver")

        if driver is not None:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"Скриншот при падении: {report.when}",
                    attachment_type=allure.attachment_type.PNG
                )

            except WebDriverException:
                pass
