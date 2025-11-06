import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from locators import MainPage, RegisterPage, LoginPage
from generators import generate_credentials
from urls import BASE_URL 


class RegisterMethod:
    @staticmethod
    def _register(driver, wait):
        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(MainPage().LOGIN_BUTTON_MAIN)).click()
        wait.until(EC.element_to_be_clickable(LoginPage().REGISTER_LINK)).click()
        email, password, name = generate_credentials()
        wait.until(EC.visibility_of_element_located(RegisterPage().REGISTER_NAME_INPUT)).send_keys(name)
        wait.until(EC.visibility_of_element_located(RegisterPage().REGISTER_EMAIL_INPUT)).send_keys(email)
        wait.until(EC.visibility_of_element_located(RegisterPage().REGISTER_PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(RegisterPage().REGISTER_SUBMIT_BUTTON)).click()
        wait.until(EC.url_contains(BASE_URL + "/login"))
        return email, password
    
class LoginMethod:
    @staticmethod
    def _login(driver, wait, email, password):
        wait.until(EC.visibility_of_element_located(LoginPage().EMAIL_INPUT_LOGIN)).send_keys(email)
        wait.until(EC.visibility_of_element_located(LoginPage().PASSWORD_INPUT_LOGIN)).send_keys(password)
        wait.until(EC.element_to_be_clickable(LoginPage().LOGIN_BUTTON_LOGIN)).click()

@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(BASE_URL)
    yield driver
    driver.delete_all_cookies()
    driver.quit()
    print("Браузер закрыт")

@pytest.fixture(scope="function")
def wait(driver):
    wait = WebDriverWait(driver, 10)
    return wait
