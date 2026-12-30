
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        """Ожидает появления элемента и возвращает его."""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click_element(self, locator):
        """Ожидает кликабельности элемента и нажимает на него."""
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def get_element_text(self, locator):
        """Возвращает текст элемента."""
        return self.find_element(locator).text

    def wait_for_element_invisibility(self, locator):
        """Ожидает исчезновения элемента."""
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )
