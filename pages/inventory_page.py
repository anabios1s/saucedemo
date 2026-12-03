from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from pages.cart_page import CartPage
import allure


class InventoryPage(BasePage):

    TITLE = (By.CLASS_NAME, "title")
    PRODUCTS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    CART = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    @allure.step("Получить заголовок страницы каталога")
    def get_title(self):
        return self.get_text(self.TITLE)

    @allure.step("Получить список товаров в каталоге")
    def get_products(self):
        return self.find_all(self.PRODUCTS)

    @allure.step("Получить названия товаров")
    def get_product_names(self):
        return [
            element.text
            for element in self.find_all(self.PRODUCT_NAMES)
        ]

    @allure.step("Получить цены товаров")
    def get_product_prices(self):
        return [
            float(element.text.replace("$", ""))
            for element in self.find_all(self.PRODUCT_PRICES)
        ]

    @allure.step("Добавить товар в корзину: {product_name}")
    def add_product_to_cart(self, product_name):
        locator = (
            By.XPATH,
            f"//div[text()='{product_name}']"
            "/ancestor::div[@class='inventory_item']"
            "//button[text()='Add to cart']"
        )
        self.click(locator)
        return self

    @allure.step("Удалить товар из корзины: {product_name}")
    def remove_product_from_cart(self, product_name):
        locator = (
            By.XPATH,
            f"//div[text()='{product_name}']"
            "/ancestor::div[@class='inventory_item']"
            "//button[text()='Remove']"
        )

        self.click(locator)
        return self

    @allure.step("Получить количество товаров на счётчике корзины")
    def get_cart_count(self):
        elements = self.find_elements(self.CART_BADGE)

        if elements:
            return int(elements[0].text)

        return 0

    @allure.step("Перейти в корзину")
    def open_cart(self):
        self.click(self.CART)

        cart_page = CartPage(self.driver)
        cart_page.wait_until_loaded()

        return cart_page

    @allure.step("Отсортировать товары: {value}")
    def sort_products(self, value):
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(value)
        return self
