from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators


def test_open_constructor(driver):
    """Проверка перехода в конструктор."""

    main_page = MainPage(driver)

    main_page.click_order_feed()
    main_page.click_constructor()

    assert driver.current_url == "https://stellarburgers.education-services.ru/"


def test_open_ingredient_modal(driver):
    """Проверка открытия окна с деталями ингредиента."""

    main_page = MainPage(driver)

    main_page.open_ingredient("Флюоресцентная булка R2-D3")

    assert main_page.find_element(
        MainPageLocators.INGREDIENT_MODAL_TITLE
    ).is_displayed()


def test_close_ingredient_modal(driver):
    """Проверка закрытия окна с деталями ингредиента."""

    main_page = MainPage(driver)

    main_page.open_ingredient("Флюоресцентная булка R2-D3")
    main_page.close_ingredient_modal()

    assert main_page.wait_for_element_invisibility(
        MainPageLocators.INGREDIENT_MODAL
    )


def test_add_ingredient_increases_counter(driver):
    """Проверка увеличения счётчика ингредиента."""

    main_page = MainPage(driver)

    ingredient_name = "Флюоресцентная булка R2-D3"

    initial_count = main_page.get_ingredient_counter(
        ingredient_name
    )

    main_page.drag_ingredient_to_constructor(ingredient_name)

    main_page.wait.until(
        lambda driver: main_page.get_ingredient_counter(
            ingredient_name
        ) > initial_count
    )

    new_count = main_page.get_ingredient_counter(
        ingredient_name
    )

    assert new_count > initial_count