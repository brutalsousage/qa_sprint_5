import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPage, LoginPage, RegisterPage, AccountPage
from conftest import RegisterMethod
from urls import BASE_URL

def test_transition_to_personal_cabinet(driver, wait):
    email, password = RegisterMethod._register(driver, wait)
    driver.get(BASE_URL)
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_BUTTON_MAIN)).click()
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT_LOGIN)).send_keys(email)
    wait.until(EC.visibility_of_element_located(LoginPage.PASSWORD_INPUT_LOGIN)).send_keys(password)
    wait.until(EC.element_to_be_clickable(LoginPage.LOGIN_BUTTON_LOGIN)).click()
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()

    wait.until(EC.visibility_of_element_located(AccountPage.PERSONAL_CABINET_TITLE))

    title_element = driver.find_element(*AccountPage.PERSONAL_CABINET_TITLE)
    assert "В этом разделе вы можете изменить свои персональные данные" in title_element.text
    assert "/account/profile" in driver.current_url
