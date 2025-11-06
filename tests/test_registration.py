import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPage, LoginPage, RegisterPage
from generators import generate_credentials

def test_successful_registration(driver, wait):
    email, password, name = generate_credentials()
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_BUTTON_MAIN)).click()
    wait.until(EC.element_to_be_clickable(LoginPage.REGISTER_LINK)).click()
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_NAME_INPUT)).send_keys(name)
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_EMAIL_INPUT)).send_keys(email)
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_PASSWORD_INPUT)).send_keys(password)
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_SUBMIT_BUTTON)).click()
    wait.until(EC.url_contains("/login"))
    assert "/login" in driver.current_url

def test_short_password_error(driver, wait):
    email, password, name = generate_credentials()
    short_password = "123"
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_BUTTON_MAIN)).click()
    wait.until(EC.element_to_be_clickable(LoginPage.REGISTER_LINK)).click()
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_NAME_INPUT)).send_keys(name)
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_EMAIL_INPUT)).send_keys(email)
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_PASSWORD_INPUT)).send_keys(short_password)
    wait.until(EC.element_to_be_clickable(RegisterPage.REGISTER_SUBMIT_BUTTON)).click()
    error = wait.until(EC.visibility_of_element_located(RegisterPage.REGISTER_ERROR_MESSAGE))
    assert "Некорректный пароль" in error.text
