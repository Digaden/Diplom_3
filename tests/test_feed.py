import allure
from pages.feed_page import FeedPage
from pages.constructor_page import ConstructorPage
import pytest

@allure.feature("Лента заказов")
class TestFeedCounters:

    @allure.title("Проверка счётчиков до и после создания заказа")
    @pytest.mark.parametrize("add_ingredient_count", [2])
    def test_feed_counters_increase(self, driver, add_ingredient_count):
        feed = FeedPage(driver)
        constructor_page = ConstructorPage(driver)

        # 1) Получаем стартовые счётчики
        feed.open("feed")
        total_before = feed.get_total_all_time()
        today_before = feed.get_total_today()

        # 2) Создаем новый заказ через UI
        constructor_page.open("constructor")  # Открываем страницу конструктора
        for i in range(add_ingredient_count):
            constructor_page.add_ingredient_via_drag_and_drop(index=i)  # Добавляем ингредиенты
        constructor_page.click_order()  # Нажимаем на кнопку оформления заказа

        # 3) Обновляем страницу ленты
        feed.open("feed")
        total_after = feed.get_total_all_time()
        today_after = feed.get_total_today()

        assert total_after > total_before, "Общий счётчик не увеличился"
        assert today_after >= today_before + 1, "Счётчик сегодня не увеличился минимум на 1"

    @allure.title("Проверка появления заказа в «В работе»")
    def test_order_appearance_in_progress(self, driver):
        feed = FeedPage(driver)
        constructor_page = ConstructorPage(driver)

        # Создаем новый заказ через UI
        constructor_page.open("constructor")
        constructor_page.add_ingredient_via_drag_and_drop(index=0) 
        constructor_page.add_ingredient_via_drag_and_drop(index=1)
        constructor_page.click_order()  # Нажимаем на кнопку оформления заказа

        # 4) Проверяем, что наш номер есть в списке «В работе»
        feed.open("feed")
        in_progress = feed.get_in_progress_orders()

        # Предполагаем, что номер заказа автоматом добавляется, или надо будет получить его
        order_number = "some_order_number"  # Это нужно заменить на реальный номер заказа после оформления
        assert str(order_number) in in_progress, f"Заказ #{order_number} не найден в «В работе»"