from selenium.webdriver.common.by import By


class OrderFeedLocators:

    # Статистика заказов
    ORDERS_TOTAL = (
        By.CSS_SELECTOR,
        'p[class*="OrderFeed_number"]'
    )

    # Блок заказов в работе
    IN_PROGRESS_TITLE = (
        By.XPATH,
        "//p[text()='В работе:']"
    )

    IN_PROGRESS_LIST = (
        By.CSS_SELECTOR,
        'ul[class*="OrderFeed_orderListReady"]'
    )

    # Номера заказов в работе
    IN_PROGRESS_ORDERS = (
        By.CSS_SELECTOR,
        'ul.OrderFeed_orderListReady__1YFem li.text_type_digits-default'
    )