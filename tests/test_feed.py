import allure
from pages.feed_page import FeedPage
from conftest import get_all_ingredient_ids, create_order_via_api, api_session

@allure.feature("Лента заказов")
@allure.title("При создании нового заказа счётчики увеличиваются и он появляется в «В работе»")
def test_feed_counters_and_order_appearance(driver):
    feed = FeedPage(driver)
    # 1) Получаем стартовые счётчики
    feed.open("feed")
    total_before = feed.get_total_all_time()
    today_before = feed.get_total_today()

    # 2) Создаём новый заказ через API (гость)
    ingredients = get_all_ingredient_ids(api_session)[:2]
    order_number = create_order_via_api(api_session, ingredients)

    # 3) Обновляем страницу ленты
    feed.open("feed")
    total_after = feed.get_total_all_time()
    today_after = feed.get_total_today()

    assert total_after > total_before, "Общий счётчик не увеличился"
    assert today_after >= today_before + 1, "Счётчик сегодня не увеличился минимум на 1"

    # 4) Проверяем, что наш номер есть в списке «В работе»
    in_progress = feed.get_in_progress_orders()
    assert str(order_number) in in_progress, f"Заказ #{order_number} не найден в «В работе»"