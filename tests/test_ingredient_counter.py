import allure
from pages.main_page import MainPage
from pages.constructor_page import ConstructorPage

@allure.feature("Счётчик ингредиента")
@allure.title("При добавлении ингредиента счётчик на карточке увеличивается")
def test_ingredient_counter_increases(driver):
    main = MainPage(driver)
    ctor = ConstructorPage(driver)
    main.open()
    
    before = main.get_counter_for_ingredient(0)
    
    # Перетаскиваем первый ингредиент в конструктор
    ctor.add_ingredient_via_drag_and_drop(0)
    after = main.get_counter_for_ingredient(0)
    
    assert after == before + 1, "Счётчик ингредиента не увеличился."