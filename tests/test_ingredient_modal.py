import allure
from pages.main_page import MainPage

@allure.feature("Модалка ингредиента")
@allure.title("Открытие и закрытие всплывающего окна ингредиента")
def test_ingredient_modal_open_close(driver):
    page = MainPage(driver)
    page.open()
    page.click_any_ingredient()
    
    # Проверяем, что модалка открылась
    assert page.is_modal_visible(), "Модалка ингредиента не открылась."
    
    # Закрываем модалку
    page.close_modal()
    
    # Проверяем, что модалка закрылась
    assert not page.is_modal_visible(), "Модалка ингредиента не закрылась."