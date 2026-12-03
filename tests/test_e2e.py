from pages.login_page import LoginPage

from models.user import User
from models.customer import Customer


def test_e2e_purchase(driver):
    user = User("standard_user", "secret_sauce")
    customer = Customer("Jane", "Doe", "123456")
    product = "Sauce Labs Backpack"

    inventory_page = (
        LoginPage(driver)
        .open()
        .login_successfully(user)
    )

    assert inventory_page.get_title() == "Products"

    cart_page = (
        inventory_page
        .add_product_to_cart(product)
        .open_cart()
    )

    assert cart_page.get_product_names() == [product]
    assert cart_page.get_products_count() == 1

    overview_page = (
        cart_page
        .checkout()
        .fill_information(customer)
        .continue_checkout()
    )

    assert overview_page.get_product_names() == [product]

    complete_page = overview_page.finish_checkout()

    assert complete_page.get_title() == "Checkout: Complete!"
    assert complete_page.get_complete_header() == "Thank you for your order!"
