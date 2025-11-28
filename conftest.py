import pytest
import requests
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from utils.urls import BASE_URL  # Импортируем базовый URL из нового модуля

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        service = ChromeService(ChromeDriverManager().install())
        dr = webdriver.Chrome(service=service)
    else:
        service = FirefoxService(GeckoDriverManager().install())
        dr = webdriver.Firefox(service=service)
    dr.maximize_window()
    dr.implicitly_wait(5)
    yield dr
    dr.quit()

@pytest.fixture(scope="session")
def api_session():
    return requests.Session()