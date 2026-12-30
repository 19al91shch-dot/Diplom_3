
from pages.login_page import LoginPage


def test_login_registered_user(driver, registered_user):
    """Проверка входа зарегистрированного пользователя."""

    driver.get(
        "https://stellarburgers.education-services.ru/login"
    )

    login_page = LoginPage(driver)

    login_page.login(
        registered_user["email"],
        registered_user["password"]
    )

    assert driver.current_url.rstrip("/") == (
        "https://stellarburgers.education-services.ru"
    )
