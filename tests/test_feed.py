import allure
from pages.feed_page import FeedPage
from pages.constructor_page import ConstructorPage
import pytest

@allure.feature("Лента заказов")
class TestFeedCounters:

    @allure.title("Проверка увеличения общего счётчика за всё время")
    @pytest.mark.parametrize("add_ingredient_count", [2])
    def test_feed_total_counter_increase(self, driver, add_ingredient_count):
        """Проверка увеличения общего счётчика за всё время."""
        feed = FeedPage(driver)
        constructor_page = ConstructorPage(driver)

        with allure.step("Открываем страницу ленты заказов"):
            feed.open("feed")
        
        with allure.step("Получаем стартовые счётчики"):
            total_before = feed.get_total_all_time()

        with allure.step("Создаем новый заказ через UI"):
            constructor_page.open("constructor")
            for i in range(add_ingredient_count):
                constructor_page.add_ingredient_via_drag_and_drop(index=i)
            constructor_page.click_order()

        with allure.step("Обновляем страницу ленты"):
            feed.open("feed")
            total_after = feed.get_total_all_time()

        assert total_after > total_before, "Общий счётчик не увеличился"

    @allure.title("Проверка увеличения счётчика заказов выполненных сегодня")
    @pytest.mark.parametrize("add_ingredient_count", [2])
    def test_feed_today_counter_increase(self, driver, add_ingredient_count):
        """Проверка увеличения счётчика заказов выполненных сегодня."""
        feed = FeedPage(driver)
        constructor_page = ConstructorPage(driver)

        with allure.step("Открываем страницу ленты заказов"):
            feed.open("feed")
        
        with allure.step("Получаем стартовые счётчики"):
            today_before = feed.get_total_today()

        with allure.step("Создаем новый заказ через UI"):
            constructor_page.open("constructor")
            for i in range(add_ingredient_count):
                constructor_page.add_ingredient_via_drag_and_drop(index=i)
            constructor_page.click_order()

        with allure.step("Обновляем страницу ленты"):
            feed.open("feed")
            today_after = feed.get_total_today()

        assert today_after >= today_before + 1, "Счётчик сегодня не увеличился минимум на 1"

    @allure.title("Проверка появления заказа в «В работе»")
    def test_order_appearance_in_progress(self, driver):
        """Проверка появления заказа в секции «В работе»."""
        feed = FeedPage(driver)
        constructor_page = ConstructorPage(driver)

        with allure.step("Создаем новый заказ через UI"):
            constructor_page.open("constructor")
            constructor_page.add_ingredient_via_drag_and_drop(index=0)
            constructor_page.add_ingredient_via_drag_and_drop(index=1)
            constructor_page.click_order()

        with allure.step("Получаем номер заказа из модального окна"):
            order_number = constructor_page.get_order_number()

        with allure.step("Проверяем, что наш номер есть в списке «В работе»"):
            feed.open("feed")
            in_progress = feed.get_in_progress_orders()

        assert str(order_number) in in_progress, f"Заказ #{order_number} не найден в «В работе»"