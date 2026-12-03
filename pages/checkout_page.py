from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from models.customer import Customer
import allure


class CheckoutPage(BasePage):

    TITLE = (By.CLASS_NAME, "title")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Получить заголовок страницы заполнения данных покупателя")
    def get_title(self):
        return self.get_text(self.TITLE)

    @allure.step("Ввести имя покупателя: {first_name}")
    def enter_first_name(self, first_name):
        self.send_keys(self.FIRST_NAME, first_name)
        return self

    @allure.step("Ввести фамилию покупателя: {last_name}")
    def enter_last_name(self, last_name):
        self.send_keys(self.LAST_NAME, last_name)
        return self

    @allure.step("Ввести почтовый индекс: {postal_code}")
    def enter_postal_code(self, postal_code):
        self.send_keys(self.POSTAL_CODE, postal_code)
        return self

    @allure.step("Заполнить данные покупателя")
    def fill_information(self, customer: Customer):
        self.enter_first_name(customer.first_name)
        self.enter_last_name(customer.last_name)
        self.enter_postal_code(customer.postal_code)
        return self

    @allure.step("Нажать кнопку Continue")
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Перейти к проверке заказа")
    def continue_checkout(self):
        self.click_continue()
        return CheckoutOverviewPage(self.driver)

    @allure.step("Отменить оформление заказа на этапе заполнения данных")
    def cancel(self):
        self.click(self.CANCEL_BUTTON)

    @allure.step("Получить сообщение об ошибке оформления")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)


class CheckoutOverviewPage(BasePage):

    TITLE = (By.CLASS_NAME, "title")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")

    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")

    @allure.step("Получить заголовок страницы проверки заказа")
    def get_title(self):
        return self.get_text(self.TITLE)

    @allure.step("Получить наименования товаров в заказе")
    def get_product_names(self):
        return [
            element.text
            for element in self.find_all(self.PRODUCT_NAMES)
        ]

    @allure.step("Получить цены товаров в заказе")
    def get_product_prices(self):
        return [
            float(element.text.replace("$", ""))
            for element in self.find_all(self.PRODUCT_PRICES)
        ]

    @allure.step("Получить стоимость товаров без налога")
    def get_subtotal(self):
        return float(self.get_text(self.SUBTOTAL).split("$")[1])

    @allure.step("Получить размер налога")
    def get_tax(self):
        return float(self.get_text(self.TAX).split("$")[1])

    @allure.step("Получить итоговую стоимость заказа")
    def get_total(self):
        return float(self.get_text(self.TOTAL).split("$")[1])

    @allure.step("Завершить оформление заказа")
    def finish_checkout(self):
        self.click(self.FINISH_BUTTON)
        return CheckoutCompletePage(self.driver)

    @allure.step("Отменить оформление заказа на этапе проверки")
    def cancel(self):
        self.click(self.CANCEL_BUTTON)


class CheckoutCompletePage(BasePage):

    TITLE = (By.CLASS_NAME, "title")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    @allure.step("Получить заголовок страницы завершения заказа")
    def get_title(self):
        return self.get_text(self.TITLE)

    @allure.step("Получить сообщение об успешном оформлении")
    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("Получить текст подтверждения заказа")
    def get_complete_text(self):
        return self.get_text(self.COMPLETE_TEXT)

    def back_home(self):
        self.click(self.BACK_HOME_BUTTON)
