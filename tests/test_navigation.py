import allure
from pages.main_page import MainPage

@allure.feature("Навигация")
@allure.title("Переход по клику на «Конструктор»")
def test_go_to_constructor(driver):
    page = MainPage(driver)
    page.open()
    page.go_to_constructor()
    assert "constructor" in driver.current_url.lower()

@allure.feature("Навигация")
@allure.title("Переход по клику на «Лента заказов»")
def test_go_to_feed(driver):
    page = MainPage(driver)
    page.open()
    page.go_to_feed()
    assert "feed" in driver.current_url.lower()