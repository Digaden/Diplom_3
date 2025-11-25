import pytest
import requests
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

BASE_URL = "https://stellarburgers.education-services.ru"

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

def get_all_ingredient_ids(api_session):
    resp = api_session.get(f"{BASE_URL}/api/ingredients")
    data = resp.json().get("data", [])
    return [item["_id"] for item in data]

def create_order_via_api(api_session, ingredients):
    resp = api_session.post(f"{BASE_URL}/api/orders", json={"ingredients": ingredients})
    return resp.json()["order"]["number"]