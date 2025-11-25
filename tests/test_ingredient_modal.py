import allure
from pages.main_page import MainPage

@allure.feature("Модалка ингредиента")
@allure.title("Открытие и закрытие всплывающего окна ингредиента")
def test_ingredient_modal_open_close(driver):
    page = MainPage(driver)
    page.open()
    page.click_any_ingredient()
    assert page.find(page.MODAL_CONTAINER)
    page.close_modal()
    # после закрытия модалки контейнера не должно быть видно
    elems = driver.find_elements(*page.MODAL_CONTAINER)
    assert len(elems) == 0