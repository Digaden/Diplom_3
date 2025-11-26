import allure
from pages.main_page import MainPage

@allure.feature("Навигация")
@allure.title("Переход по клику на «Конструктор»")
def test_go_to_constructor(driver):
    page = MainPage(driver)
    page.open()
    page.go_to_constructor()
    
    # Проверка текущего URL
    assert page.is_on_constructor_page(), "Не удалось перейти на страницу конструктора."

@allure.feature("Навигация")
@allure.title("Переход по клику на «Лента заказов»")
def test_go_to_feed(driver):
    page = MainPage(driver)
    page.open()
    page.go_to_feed()
    
    # Проверка текущего URL
    assert page.is_on_feed_page(), "Не удалось перейти на страницу ленты заказов."