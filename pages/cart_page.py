from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.support import expected_conditions as EC
import allure

class CartPage(BasePage):

    TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_QUANTITY = (By.CLASS_NAME, "cart_quantity")

    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_LIST = (By.CLASS_NAME, "cart_list")

    @allure.step("Получить заголовок страницы корзины")
    def get_title(self):
        return self.get_text(self.TITLE)

    @allure.step("Получить список товаров в корзине")
    def get_products(self):
        return self.find_elements(self.CART_ITEMS)

    @allure.step("Получить количество товаров в корзине")
    def get_products_count(self):
        return len(self.get_products())

    @allure.step("Получить названия товаров в корзине")
    def get_product_names(self):
        return [
            element.text
            for element in self.find_elements(self.PRODUCT_NAMES)
        ]

    @allure.step("Получить цены товаров в корзине")
    def get_product_prices(self):
        return [
            float(element.text.replace("$", ""))
            for element in self.find_elements(self.PRODUCT_PRICES)
        ]

    @allure.step("Удалить товар из корзины: {product_name}")
    def remove_product(self, product_name):
        locator = (
            By.XPATH,
            f"//div[text()='{product_name}']"
            "/ancestor::div[@class='cart_item']"
            "//button[text()='Remove']"
        )
        self.click(locator)
        return self

    @allure.step("Вернуться к покупкам")
    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    @allure.step("Перейти к оформлению заказа")
    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)

    @allure.step("Дождаться отображения корзины")
    def wait_until_loaded(self):
        self.wait.until(EC.url_contains("cart.html"))
        self.find(self.CART_LIST)
