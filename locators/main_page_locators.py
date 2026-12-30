
from selenium.webdriver.common.by import By


class MainPageLocators:

    # Навигация
    CONSTRUCTOR_BUTTON = (By.CSS_SELECTOR, 'a[href="/"]')
    ORDER_FEED_BUTTON = (By.CSS_SELECTOR, 'a[href="/feed"]')

    # Ингредиенты
    INGREDIENT_CARDS = (
        By.CSS_SELECTOR,
        'a[href^="/ingredient/"]'
    )
    INGREDIENT_NAME = (
        By.CSS_SELECTOR,
        'p[class*="ingredient__text"]'
    )
    INGREDIENT_COUNTER = (
        By.CSS_SELECTOR,
        'p[class*="counter_counter__num"]'
    )

    # Модальное окно ингредиента
    INGREDIENT_MODAL = (
        By.CSS_SELECTOR,
        'div[class*="Modal_modal__contentBox"]'
    )
    INGREDIENT_MODAL_TITLE = (
        By.XPATH,
        "//h2[text()='Детали ингредиента']"
    )
    CLOSE_MODAL_BUTTON = (
        By.CSS_SELECTOR,
        'button[class*="Modal_modal__close"]'
    )

    # Конструктор
    CONSTRUCTOR_BASKET = (
        By.CSS_SELECTOR,
        'ul[class*="BurgerConstructor_basket__list"]'
    )
    ORDER_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Оформить заказ']"
    )

    # Модальное окно оформленного заказа
    ORDER_MODAL = (
        By.CSS_SELECTOR,
        'div[class*="Modal_modal__contentBox"]'
    )

    # Номер оформленного заказа
    ORDER_NUMBER = (
        By.CSS_SELECTOR,
        'h2[class*="Modal_modal__title__"]'
    )


