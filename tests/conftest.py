
import pytest
from selenium import webdriver

from helpers import (
    generate_random_email,
    generate_random_password,
    generate_random_name
)

from pages.register_page import RegisterPage
from pages.login_page import LoginPage

BASE_URL = "https://stellarburgers.education-services.ru/"


@pytest.fixture(params=["chrome", "firefox"], ids=["Chrome", "Firefox"])
def driver(request):
    """Создаёт браузер и открывает Stellar Burgers."""

    browser = request.param

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()

    try:
        driver.maximize_window()
        driver.get(BASE_URL)
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def registered_user(driver):
    """Регистрирует нового пользователя."""

    name = generate_random_name()
    email = generate_random_email()
    password = generate_random_password()

    driver.get(f"{BASE_URL}register")

    register_page = RegisterPage(driver)
    register_page.register(name, email, password)

    print("\nРезультат регистрации:")
    print("Текущий URL:", driver.current_url)

    print(
        "Текст страницы:",
        driver.find_element("tag name", "body").text
    )

    print(
        "Текущий URL после ожидания:",
        driver.current_url
    )

    return {
        "name": name,
        "email": email,
        "password": password
    }


@pytest.fixture
def authorized_user(driver, registered_user):
    """Регистрирует нового пользователя и авторизует его."""

    driver.get(f"{BASE_URL}login")

    login_page = LoginPage(driver)
    login_page.login(
        registered_user["email"],
        registered_user["password"]
    )

    return registered_user
