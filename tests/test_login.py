import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPage, LoginPage, RegisterPage, ForgotPasswordPage, AccountPage
from conftest import RegisterMethod
from urls import BASE_URL


def test_login_from_main(driver, wait):
    email, password = RegisterMethod._register(driver, wait)
    driver.get(BASE_URL)
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_BUTTON_MAIN)).click()
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT_LOGIN)).send_keys(email)
    wait.until(EC.visibility_of_element_located(LoginPage.PASSWORD_INPUT_LOGIN)).send_keys(password)
    wait.until(EC.element_to_be_clickable(LoginPage.LOGIN_BUTTON_LOGIN)).click()
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()
    wait.until(EC.url_contains("/account/profile"))
    assert "/account/profile" in driver.current_url
    wait.until(EC.visibility_of_element_located(AccountPage.PERSONAL_CABINET_TITLE))


def test_login_from_personal_cabinet_button(driver, wait):
    email, password = RegisterMethod._register(driver, wait)
    driver.get(BASE_URL)
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT_LOGIN)).send_keys(email)
    wait.until(EC.visibility_of_element_located(LoginPage.PASSWORD_INPUT_LOGIN)).send_keys(password)
    wait.until(EC.element_to_be_clickable(LoginPage.LOGIN_BUTTON_LOGIN)).click()
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()
    wait.until(EC.url_contains("/account/profile"))
    assert "/account/profile" in driver.current_url
    wait.until(EC.visibility_of_element_located(AccountPage.PERSONAL_CABINET_TITLE))


def test_login_from_register_page(driver, wait):
    email, password = RegisterMethod._register(driver, wait)
    driver.get(BASE_URL)
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_BUTTON_MAIN)).click()
    wait.until(EC.element_to_be_clickable(LoginPage.REGISTER_LINK)).click()
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_LOGIN_LINK)).click()
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT_LOGIN)).send_keys(email)
    wait.until(EC.visibility_of_element_located(LoginPage.PASSWORD_INPUT_LOGIN)).send_keys(password)
    wait.until(EC.element_to_be_clickable(LoginPage.LOGIN_BUTTON_LOGIN)).click()
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()
    wait.until(EC.url_contains("/account/profile"))
    assert "/account/profile" in driver.current_url
    wait.until(EC.visibility_of_element_located(AccountPage.PERSONAL_CABINET_TITLE))


def test_login_from_forgot_password_page(driver, wait):
    email, password = RegisterMethod._register(driver, wait)
    driver.get(BASE_URL)
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_BUTTON_MAIN)).click()
    wait.until(EC.element_to_be_clickable(LoginPage.FORGOT_PASSWORD_LINK)).click()
    wait.until(EC.element_to_be_clickable(ForgotPasswordPage.FORGOT_PASSWORD_LOGIN_LINK)).click()
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT_LOGIN)).send_keys(email)
    wait.until(EC.visibility_of_element_located(LoginPage.PASSWORD_INPUT_LOGIN)).send_keys(password)
    wait.until(EC.element_to_be_clickable(LoginPage.LOGIN_BUTTON_LOGIN)).click()
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()
    wait.until(EC.url_contains("/account/profile"))
    assert "/account/profile" in driver.current_url
    wait.until(EC.visibility_of_element_located(AccountPage.PERSONAL_CABINET_TITLE))
