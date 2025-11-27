import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .urls import BASE_URL

class BasePage:
    BASE_URL = BASE_URL

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открытие страницы по пути: {path}")
    def open(self, path=""):
        """Открывает заданный путь на странице."""
        self.driver.get(self.BASE_URL + path)

    @allure.step("Клик по элементу: {locator}")
    def click(self, locator):
        """Кликает по элементу, если он доступен."""
        self._wait_until_clickable(locator).click()

    @allure.step("Поиск элемента: {locator}")
    def find(self, locator):
        """Находит элемент и возвращает его."""
        return self._wait_until_visible(locator)

    @allure.step("Поиск всех элементов: {locator}")
    def finds(self, locator):
        """Находит все элементы и возвращает их."""
        return self._wait_until_visible_all(locator)

    @allure.step("Получение текста элемента: {locator}")
    def get_text(self, locator):
        """Получает текст элемента."""
        return self.find(locator).text

    @allure.step("Ожидание, пока элемент не станет доступен для клика: {locator}")
    def _wait_until_clickable(self, locator):
        """Ожидает, пока элемент не станет доступен для клика."""
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator))

    @allure.step("Ожидание, пока элемент не станет видимым: {locator}")
    def _wait_until_visible(self, locator):
        """Ожидает, пока элемент не станет видимым."""
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание, пока все элементы не станут видимыми: {locator}")
    def _wait_until_visible_all(self, locator):
        """Ожидает, пока все элементы не станут видимыми."""
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_all_elements_located(locator))