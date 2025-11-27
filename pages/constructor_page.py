from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from .base_page import BasePage

class ConstructorPage(BasePage):
    INGREDIENT_CARD_BY_IDX = lambda self, idx: (By.XPATH, f"(//div[@class='BurgerIngredient'])[{idx+1}]")
    CONSTRUCTOR_DROP_ZONE = (By.CLASS_NAME, "constructor__drop-container")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_MODAL = (By.CSS_SELECTOR, ".OrderDetails")
    ORDER_NUMBER = (By.CSS_SELECTOR, ".OrderDetails__number")

    @allure.step("Перетаскивание ингредиента с индексом {index} в зону конструктора")
    def add_ingredient_via_drag_and_drop(self, index=0):
        """Перетаскивает ингредиент в зону конструктора."""
        src = self.find(self.INGREDIENT_CARD_BY_IDX(index))
        dst = self.find(self.CONSTRUCTOR_DROP_ZONE)
        ActionChains(self.driver).drag_and_drop(src, dst).perform()

    @allure.step("Нажатие кнопки оформления заказа")
    def click_order(self):
        """Нажимает на кнопку оформления заказа."""
        self.click(self.ORDER_BUTTON)

    @allure.step("Получение номера заказа")
    def get_order_number(self):
        """Получает номер заказа после его оформления."""
        self.find(self.ORDER_MODAL)
        return self.get_text(self.ORDER_NUMBER)