import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from config.settings import BASE_URL
from models.user import User


class LoginPage(BasePage):

    URL = BASE_URL

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Открыть страницу авторизации")
    def open(self):
        super().open(self.URL)
        return self

    @allure.step("Ввести имя пользователя: {username}")
    def enter_username(self, username):
        self.send_keys(self.USERNAME, username)
        return self

    def enter_password(self, password):
        with allure.step("Ввести пароль"):
            self.send_keys(self.PASSWORD, password)
        return self

    @allure.step("Нажать кнопку Login")
    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, user: User):
        with allure.step("Выполнить авторизацию"):
            self.enter_username(user.username)
            self.enter_password(user.password)
            self.click_login()

    def login_successfully(self, user: User):
        with allure.step("Авторизоваться и перейти в каталог"):
            self.login(user)
            self.wait.until(EC.url_contains("inventory.html"))

        return InventoryPage(self.driver)

    @allure.step("Получить сообщение об ошибке")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
