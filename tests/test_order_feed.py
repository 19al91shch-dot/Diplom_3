from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


def test_open_order_feed(driver):
    """Проверка перехода в ленту заказов."""

    main_page = MainPage(driver)
    main_page.click_order_feed()

    order_feed_page = OrderFeedPage(driver)

    assert driver.current_url == (
        "https://stellarburgers.education-services.ru/feed"
    )
    assert order_feed_page.is_in_progress_title_visible()


def test_get_orders_statistics(driver, registered_user):
    """Проверка отображения статистики заказов."""

    main_page = MainPage(driver)
    main_page.click_order_feed()

    order_feed_page = OrderFeedPage(driver)
    statistics = order_feed_page.get_orders_statistics()

    assert len(statistics) == 2
    assert all(number >= 0 for number in statistics)


def test_created_order_appears_in_progress(driver, authorized_user):
    """Проверка появления оформленного заказа в разделе «В работе»."""

    main_page = MainPage(driver)

    # Добавляем булку
    main_page.drag_ingredient_to_constructor(
        "Флюоресцентная булка R2-D3"
    )

    # Добавляем начинку
    main_page.drag_ingredient_to_constructor(
        "Мясо бессмертных моллюсков Protostomia"
    )

    # Оформляем заказ
    main_page.create_order()

    # Получаем номер заказа
    order_number = main_page.get_order_number()

    assert order_number.isdigit()
    assert int(order_number) > 0

    # Переходим в ленту заказов
    main_page.click_order_feed()

    order_feed_page = OrderFeedPage(driver)

    # Ждём появления номера заказа в разделе «В работе»
    order_feed_page.wait.until(
        lambda driver: order_number
        in order_feed_page.get_in_progress_orders()
    )

    assert order_number in order_feed_page.get_in_progress_orders()  