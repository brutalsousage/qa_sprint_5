import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPage, LoginPage, AccountPage  # Импортируем классы локаторов
from conftest import RegisterMethod
from urls import BASE_URL # Импортируем метод для регистрации и логина

def test_logout(driver, wait):
    email, password = RegisterMethod._register(driver, wait)
    driver.get(BASE_URL)
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_BUTTON_MAIN)).click()
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT_LOGIN)).send_keys(email)
    wait.until(EC.visibility_of_element_located(LoginPage.PASSWORD_INPUT_LOGIN)).send_keys(password)
    wait.until(EC.element_to_be_clickable(LoginPage.LOGIN_BUTTON_LOGIN)).click()
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()
    logout_button = wait.until(EC.presence_of_element_located(AccountPage.LOGOUT_BUTTON))
    logout_button.click()
    
    # Ожидание перехода на страницу логина
    wait.until(EC.url_contains("/login"))
    
    # Проверка URL и наличия элементов страницы логина
    assert "/login" in driver.current_url
    # Дополнительная проверка: убедимся, что элементы страницы логина видимы
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT_LOGIN))
    wait.until(EC.visibility_of_element_located(LoginPage.PASSWORD_INPUT_LOGIN))
