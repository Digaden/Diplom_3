import allure
from pages.main_page import MainPage
from pages.constructor_page import ConstructorPage

@allure.feature("Счётчик ингредиента")
class TestIngredientCounter:

    @allure.title("При добавлении ингредиента счётчик на карточке увеличивается")
    def test_ingredient_counter_increases(self, driver):
        """Проверка увеличения счётчика ингредиента при добавлении."""
        main = MainPage(driver)
        ctor = ConstructorPage(driver)
        main.open()

        with allure.step("Получаем начальное значение счётчика ингредиента"):
            before = main.get_counter_for_ingredient(0)
        
        with allure.step("Перетаскиваем первый ингредиент в конструктор"):
            ctor.add_ingredient_via_drag_and_drop(0)
        
        with allure.step("Проверяем значение счётчика ингредиента после добавления"):
            after = main.get_counter_for_ingredient(0)
            assert after == before + 1, "Счётчик ингредиента не увеличился."