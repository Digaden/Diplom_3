import allure
from pages.main_page import MainPage

@allure.feature("Навигация")
class TestNavigation:

    @allure.title("Переход по клику на «Конструктор»")
    def test_go_to_constructor(self, driver):
        """Проверка перехода на страницу конструктора."""
        page = MainPage(driver)
        page.open()

        with allure.step("Кликаем на «Конструктор»"):
            page.go_to_constructor()
        
        with allure.step("Проверяем текущий URL"):
            assert page.is_on_constructor_page(), "Не удалось перейти на страницу конструктора."

    @allure.title("Переход по клику на «Лента заказов»")
    def test_go_to_feed(self, driver):
        """Проверка перехода на страницу ленты заказов."""
        page = MainPage(driver)
        page.open()

        with allure.step("Кликаем на «Лента заказов»"):
            page.go_to_feed()
        
        with allure.step("Проверяем текущий URL"):
            assert page.is_on_feed_page(), "Не удалось перейти на страницу ленты заказов."