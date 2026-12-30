from selenium.webdriver.common.by import By


class RegisterPageLocators:

    NAME_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Имя']/following-sibling::input"
    )

    EMAIL_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Email']/following-sibling::input"
    )

    PASSWORD_INPUT = (
        By.CSS_SELECTOR,
        'input[type="password"]'
    )

    REGISTER_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Зарегистрироваться']"
    )