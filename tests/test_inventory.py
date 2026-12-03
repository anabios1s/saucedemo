import pytest


def test_inventory_count(inventory_page):
    assert len(inventory_page.get_products()) == 6


@pytest.mark.parametrize(
    "sort_value, reverse",
    [
        ("lohi", False),
        ("hilo", True)
    ],
    ids=["price_ascending", "price_descending"]
)
def test_sort_by_price(inventory_page, sort_value, reverse):
    inventory_page.sort_products(sort_value)
    prices = inventory_page.get_product_prices()

    assert prices == sorted(prices, reverse=reverse)


def test_add_product_to_cart(inventory_page):
    inventory_page.add_product_to_cart("Sauce Labs Backpack")

    assert inventory_page.get_cart_count() == 1
