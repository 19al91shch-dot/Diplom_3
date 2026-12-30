from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators


class OrderFeedPage(BasePage):

    def wait_for_feed_loading(self):
        """Ожидает завершения загрузки ленты заказов."""

        self.wait.until(
            lambda driver: "Загрузка..." not in
            driver.find_element(By.TAG_NAME, "body").text
        )

    def get_orders_statistics(self):
        """Возвращает статистику выполненных заказов."""

        self.wait_for_feed_loading()

        print("\nТекущий URL:", self.driver.current_url)

        print(
            "\nТекст страницы ленты заказов:",
            self.driver.find_element(
                By.TAG_NAME,
                "body"
            ).text
        )

        paragraphs = self.driver.find_elements(
            By.TAG_NAME,
            "p"
        )

        print("\nВсе найденные элементы p:")

        for paragraph in paragraphs:
            print(
                "Текст:",
                paragraph.text,
                "| Класс:",
                paragraph.get_attribute("class")
            )

        numbers = self.driver.find_elements(
            *OrderFeedLocators.ORDERS_TOTAL
        )

        print(
            "\nНайдено элементов статистики:",
            len(numbers)
        )

        return [int(number.text) for number in numbers]

    def get_in_progress_orders(self):
        orders = self.driver.find_elements(
            *OrderFeedLocators.IN_PROGRESS_ORDERS
        )
        return [order.text for order in orders]

    def is_in_progress_title_visible(self):
        return self.find_element(
            OrderFeedLocators.IN_PROGRESS_TITLE
        ).is_displayed()