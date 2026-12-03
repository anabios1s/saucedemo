import pytest
import allure
from pages.login_page import LoginPage
from models.user import User


@allure.feature("Авторизация")
@allure.story("Успешная авторизация")
@allure.title("Вход с валидными учётными данными")
@allure.description(
    "Проверка успешного входа стандартного пользователя "
    "и перехода на страницу каталога товаров"
)
@allure.severity(allure.severity_level.CRITICAL)
def test_successful_login(driver):
    user = User("standard_user", "secret_sauce")

    inventory_page = (
        LoginPage(driver)
        .open()
        .login_successfully(user)
    )

    with allure.step("Проверить переход на страницу каталога"):
        assert "inventory.html" in driver.current_url

    with allure.step("Проверить заголовок страницы каталога"):
        assert inventory_page.get_title() == "Products"


@allure.feature("Авторизация")
@allure.story("Неуспешная авторизация")
@allure.title("Ошибка авторизации: {param_id}")
@allure.description(
    "Проверка отображения соответствующего сообщения "
    "об ошибке при неуспешной авторизации"
)
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "user, expected_error",
    [
        (
            User("", "secret_sauce"),
            "Epic sadface: Username is required",
        ),
        (
            User("standard_user", ""),
            "Epic sadface: Password is required",
        ),
        (
            User("standard_user", "wrong_password"),
            "Epic sadface: Username and password do not match any user in this service",
        ),
        (
            User("locked_out_user", "secret_sauce"),
            "Epic sadface: Sorry, this user has been locked out.",
        ),
    ],
    ids=[
        "empty_username",
        "empty_password",
        "wrong_password",
        "locked_user",
    ],
)
def test_failed_login(driver, user, expected_error):
    login_page = LoginPage(driver).open()
    login_page.login(user)

    with allure.step("Проверить сообщение об ошибке авторизации"):
        assert login_page.get_error_message() == expected_error
