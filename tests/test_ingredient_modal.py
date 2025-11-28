import allure
from pages.main_page import MainPage

@allure.feature("Модалка ингредиента")
class TestIngredientModal:

    @allure.title("Открытие и закрытие всплывающего окна ингредиента")
    def test_ingredient_modal_open_close(self, driver):
        """Проверка открытия и закрытия модального окна ингредиента."""
        page = MainPage(driver)
        page.open()

        with allure.step("Кликаем на любой ингредиент для открытия модалки"):
            page.click_any_ingredient()
        
        with allure.step("Проверяем, что модалка открылась"):
            assert page.is_modal_visible(), "Модалка ингредиента не открылась."
        
        with allure.step("Закрываем модалку"):
            page.close_modal()
        
        with allure.step("Проверяем, что модалка закрылась"):
            assert not page.is_modal_visible(), "Модалка ингредиента не закрылась."