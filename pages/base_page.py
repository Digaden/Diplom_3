from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .urls import BASE_URL

class BasePage:
    BASE_URL = BASE_URL  # Теперь используется BASE_URL из urls.py

    def __init__(self, driver):
        self.driver = driver

    def open(self, path=""):
        """Открывает заданный путь на странице."""
        self.driver.get(self.BASE_URL + path)

    def click(self, locator):
        """Кликает по элементу, если он доступен."""
        self._wait_until_clickable(locator).click()

    def find(self, locator):
        """Находит элемент и возвращает его."""
        return self._wait_until_visible(locator)

    def finds(self, locator):
        """Находит все элементы и возвращает их."""
        return self._wait_until_visible_all(locator)

    def get_text(self, locator):
        """Получает текст элемента."""
        return self.find(locator).text

    def _wait_until_clickable(self, locator):
        """Ожидает, пока элемент не станет доступен для клика."""
        return WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator))

    def _wait_until_visible(self, locator):
        """Ожидает, пока элемент не станет видимым."""
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))

    def _wait_until_visible_all(self, locator):
        """Ожидает, пока все элементы не станут видимыми."""
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_all_elements_located(locator))