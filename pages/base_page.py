from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://stellarburgers.education-services.ru/"

    def open(self, path=""):
        self.driver.get(self.base_url + path)

    def click(self, locator):
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator)).click()

    def find(self, locator):
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))

    def finds(self, locator):
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_all_elements_located(locator))

    def get_text(self, locator):
        return self.find(locator).text