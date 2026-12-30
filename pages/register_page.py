from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from locators.register_page_locators import RegisterPageLocators


class RegisterPage(BasePage):

    def register(self, name, email, password):
        """Регистрирует нового пользователя."""

        self.find_element(
            RegisterPageLocators.NAME_INPUT
        ).send_keys(name)

        self.find_element(
            RegisterPageLocators.EMAIL_INPUT
        ).send_keys(email)

        self.find_element(
            RegisterPageLocators.PASSWORD_INPUT
        ).send_keys(password)

        print(
            "\nURL перед регистрацией:",
            self.driver.current_url
        )

        # Ждём завершения загрузки страницы
        print("\nОжидаем исчезновения модального overlay...")

        self.wait_for_element_invisibility(
            (
                By.CSS_SELECTOR,
                'div[class*="Modal_modal_overlay"]'
            )
        )

        print("Overlay исчез.")

        # Нажимаем кнопку регистрации
        self.click_element(
            RegisterPageLocators.REGISTER_BUTTON
        )

        # Ждём перехода после регистрации
        self.wait.until(
            lambda driver: driver.current_url.endswith("/login")
        )

        print(
            "\nURL после регистрации:",
            self.driver.current_url
        )