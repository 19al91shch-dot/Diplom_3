


from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):

    def login(self, email, password):
        """Выполняет вход пользователя."""

        self.find_element(
            LoginPageLocators.EMAIL_INPUT
        ).send_keys(email)

        self.find_element(
            LoginPageLocators.PASSWORD_INPUT
        ).send_keys(password)

        self.wait.until(
            lambda driver: all(
                not overlay.is_displayed()
                for overlay in driver.find_elements(
                    By.CSS_SELECTOR,
                    'div[class*="Modal_modal_overlay"]'
                )
            )
        )

        self.click_element(
            LoginPageLocators.LOGIN_BUTTON
        )

        self.wait.until(
            lambda driver: driver.current_url.rstrip("/") ==
            "https://stellarburgers.education-services.ru"
        )
