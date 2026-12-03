import allure


@allure.feature("Корзина")
@allure.story("Добавление товаров")
@allure.title("Добавление нескольких товаров в корзину")
@allure.description(
    "Проверка количества и наименований товаров "
    "после добавления нескольких позиций в корзину"
)
@allure.severity(allure.severity_level.CRITICAL)
def test_multiple_products_in_cart(inventory_page):
    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ]

    for product in products:
        inventory_page.add_product_to_cart(product)

    cart_page = inventory_page.open_cart()

    with allure.step("Проверить количество товаров в корзине"):
        assert cart_page.get_products_count() == len(products)

    with allure.step("Проверить наименования товаров в корзине"):
        assert sorted(cart_page.get_product_names()) == sorted(products)


@allure.feature("Корзина")
@allure.story("Удаление товаров")
@allure.title("Удаление товара из корзины")
@allure.description(
    "Проверка отсутствия товара в корзине "
    "после его удаления"
)
@allure.severity(allure.severity_level.CRITICAL)
def test_remove_product_from_cart(inventory_page):
    product = "Sauce Labs Backpack"

    cart_page = (
        inventory_page
        .add_product_to_cart(product)
        .open_cart()
        .remove_product(product)
    )

    with allure.step("Проверить отсутствие удалённого товара"):
        assert product not in cart_page.get_product_names()

    with allure.step("Проверить, что корзина пуста"):
        assert cart_page.get_products_count() == 0
