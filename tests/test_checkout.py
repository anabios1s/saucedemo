import pytest

from models.customer import Customer


@pytest.mark.parametrize(
    "customer, expected_error",
    [
        (
            Customer("", "Doe", "123456"),
            "Error: First Name is required",
        ),
        (
            Customer("Jane", "", "123456"),
            "Error: Last Name is required",
        ),
        (
            Customer("Jane", "Doe", ""),
            "Error: Postal Code is required",
        ),
    ],
    ids=[
        "empty_first_name",
        "empty_last_name",
        "empty_postal_code",
    ],
)
def test_required_fields(checkout_page, customer, expected_error):
    checkout_page.fill_information(customer)
    checkout_page.click_continue()

    assert checkout_page.get_error_message() == expected_error


def test_checkout_total(checkout_page):
    customer = Customer("Jane", "Doe", "123456")

    overview_page = (
        checkout_page
        .fill_information(customer)
        .continue_checkout()
    )

    prices = overview_page.get_product_prices()
    subtotal = overview_page.get_subtotal()
    tax = overview_page.get_tax()
    total = overview_page.get_total()

    assert subtotal == pytest.approx(sum(prices))
    assert total == pytest.approx(subtotal + tax)
