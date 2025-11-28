from selenium.webdriver.common.by import By
from .base_page import BasePage

class MainPage(BasePage):
    CONSTRUCTOR_TAB = (By.XPATH, "//p[text()='Конструктор']")
    FEED_TAB = (By.XPATH, "//p[text()='Лента заказов']")
    INGREDIENT_CARDS = (By.CSS_SELECTOR, "div.BurgerIngredient")
    MODAL_CONTAINER = (By.CSS_SELECTOR, ".ModalModal__Content")
    MODAL_CLOSE = (By.CSS_SELECTOR, "button[class*='ModalClose']")
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, "div.Counter")

    @allure.step("Переход на страницу конструктора")
    def go_to_constructor(self):
        self.click(self.CONSTRUCTOR_TAB)

    @allure.step("Переход на страницу ленты заказов")
    def go_to_feed(self):
        self.click(self.FEED_TAB)

    @allure.step("Клик по ингредиенту с индексом {index}")
    def click_any_ingredient(self, index=0):
        cards = self.finds(self.INGREDIENT_CARDS)
        cards[index].click()

    @allure.step("Закрытие модального окна")
    def close_modal(self):
        self.click(self.MODAL_CLOSE)

    @allure.step("Получение счётчика для ингредиента с индексом {index}")
    def get_counter_for_ingredient(self, index=0):
        cards = self.finds(self.INGREDIENT_CARDS)
        try:
            return int(cards[index].find_element(*self.INGREDIENT_COUNTER).text)
        except:
            return 0