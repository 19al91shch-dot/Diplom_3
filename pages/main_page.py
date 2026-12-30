


from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    def click_constructor(self):
        """Переходит в конструктор."""
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        """Переходит в ленту заказов."""
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    def open_ingredient(self, ingredient_name):
        """Открывает окно с деталями выбранного ингредиента."""

        self.wait.until(
            EC.invisibility_of_element_located(
                MainPageLocators.INGREDIENT_MODAL
            )
        )

        ingredients = self.driver.find_elements(
            *MainPageLocators.INGREDIENT_CARDS
        )

        for ingredient in ingredients:
            name = ingredient.find_element(
                *MainPageLocators.INGREDIENT_NAME
            ).text

            if name == ingredient_name:
                self.wait.until(
                    EC.element_to_be_clickable(ingredient)
                )
                ingredient.click()
                break
        else:
            raise AssertionError(
                f"Ингредиент '{ingredient_name}' не найден"
            )

        self.wait.until(
            EC.visibility_of_element_located(
                MainPageLocators.INGREDIENT_MODAL_TITLE
            )
        )

    def close_ingredient_modal(self):
        """Закрывает окно с деталями ингредиента."""

        self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)

        self.wait_for_element_invisibility(
            MainPageLocators.INGREDIENT_MODAL
        )

    def get_ingredient_counter(self, ingredient_name):
        """Возвращает значение счётчика ингредиента."""

        ingredients = self.driver.find_elements(
            *MainPageLocators.INGREDIENT_CARDS
        )

        for ingredient in ingredients:
            name = ingredient.find_element(
                *MainPageLocators.INGREDIENT_NAME
            ).text

            if name == ingredient_name:
                counter = ingredient.find_element(
                    *MainPageLocators.INGREDIENT_COUNTER
                )
                return int(counter.text)

        raise AssertionError(
            f"Ингредиент '{ingredient_name}' не найден"
        )

    def drag_ingredient_to_constructor(self, ingredient_name):
        """Перетаскивает ингредиент в конструктор."""

        ingredients = self.driver.find_elements(
            *MainPageLocators.INGREDIENT_CARDS
        )

        for ingredient in ingredients:
            name = ingredient.find_element(
                *MainPageLocators.INGREDIENT_NAME
            ).text

            if name == ingredient_name:
                basket = self.find_element(
                    MainPageLocators.CONSTRUCTOR_BASKET
                )

                if self.driver.capabilities["browserName"] == "firefox":
                    self.driver.execute_script("""
                        const source = arguments[0];
                        const target = arguments[1];

                        const dataTransfer = new DataTransfer();

                        source.dispatchEvent(new DragEvent('dragstart', {
                            bubbles: true,
                            cancelable: true,
                            dataTransfer: dataTransfer
                        }));

                        target.dispatchEvent(new DragEvent('dragenter', {
                            bubbles: true,
                            cancelable: true,
                            dataTransfer: dataTransfer
                        }));

                        target.dispatchEvent(new DragEvent('dragover', {
                            bubbles: true,
                            cancelable: true,
                            dataTransfer: dataTransfer
                        }));

                        target.dispatchEvent(new DragEvent('drop', {
                            bubbles: true,
                            cancelable: true,
                            dataTransfer: dataTransfer
                        }));

                        source.dispatchEvent(new DragEvent('dragend', {
                            bubbles: true,
                            cancelable: true,
                            dataTransfer: dataTransfer
                        }));
                    """, ingredient, basket)

                else:
                    ActionChains(self.driver) \
                        .click_and_hold(ingredient) \
                        .move_to_element(basket) \
                        .release() \
                        .perform()

                break
        else:
            raise AssertionError(
                f"Ингредиент '{ingredient_name}' не найден"
            )

    def create_order(self):
        """Нажимает кнопку оформления заказа."""

        self.click_element(MainPageLocators.ORDER_BUTTON)

    def get_order_number(self):
        """Возвращает номер оформленного заказа."""

        order_number = self.find_element(
            MainPageLocators.ORDER_NUMBER
        )

        self.wait.until(
            lambda driver: order_number.text.strip().isdigit()
        )

        return order_number.text.strip()
