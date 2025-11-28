from selenium.webdriver.common.by import By
from .base_page import BasePage

class FeedPage(BasePage):
    TOTAL_ALL_TIME = (By.XPATH, "//p[text()='Выполнено за все время']/following-sibling::p")
    TOTAL_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня']/following-sibling::p")
    IN_PROGRESS = (By.CSS_SELECTOR, "ul.OrderFeed_list li")

    @allure.step("Получение общего количества выполненных заказов за все время")
    def get_total_all_time(self):
        return int(self.get_text(self.TOTAL_ALL_TIME))

    @allure.step("Получение общего количества выполненных заказов за сегодня")
    def get_total_today(self):
        return int(self.get_text(self.TOTAL_TODAY))

    @allure.step("Получение списка заказов в процессе выполнения")
    def get_in_progress_orders(self):
        elems = self.finds(self.IN_PROGRESS)
        return [e.text.split()[0] for e in elems]