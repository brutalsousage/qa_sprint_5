import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from locators import (
    LOGIN_BUTTON_MAIN, PERSONAL_CABINET_BUTTON_MAIN, REGISTER_LINK, EMAIL_INPUT_LOGIN, PASSWORD_INPUT_LOGIN, LOGIN_BUTTON_LOGIN,
    REGISTER_NAME_INPUT, REGISTER_EMAIL_INPUT, REGISTER_PASSWORD_INPUT, REGISTER_SUBMIT_BUTTON,
    LOGOUT_BUTTON
)
from generators import generate_credentials

def _register_and_login(driver, wait):
    print("Шаг 1: Генерация учетных данных")
    email, password, name = generate_credentials()
    print("Шаг 2: Клик по кнопке логина на главной")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_MAIN))).click()
    print("Шаг 3: Клик по ссылке регистрации")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_LINK))).click()
    print("Шаг 4: Заполнение полей регистрации")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_NAME_INPUT))).send_keys(name)
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_EMAIL_INPUT))).send_keys(email)
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_PASSWORD_INPUT))).send_keys(password)
    print("Шаг 5: Отправка формы регистрации")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_SUBMIT_BUTTON))).click()
    print("Шаг 6: Ожидание перехода на страницу логина")
    wait.until(EC.url_contains("/login"))
    print("Шаг 7: Заполнение полей логина")
    wait.until(EC.element_to_be_clickable((By.XPATH, EMAIL_INPUT_LOGIN))).send_keys(email)
    print("Шаг 8: Заполнение поля пароля логина")
    wait.until(EC.element_to_be_clickable((By.XPATH, PASSWORD_INPUT_LOGIN))).send_keys(password)
    print("Шаг 9: Отправка формы логина")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_LOGIN))).click()
    print("Шаг 10: Переход в личный кабинет")
    wait.until(EC.element_to_be_clickable((By.XPATH, PERSONAL_CABINET_BUTTON_MAIN))).click()
    print("Шаг 11: Ожидание перехода в личный кабинет")
    wait.until(EC.url_contains("/account/profile"))
    print("Шаг 12: Проверка URL личного кабинета")
    assert "/account/profile" in driver.current_url
    return email, password

def test_logout(driver):
    driver, wait = driver
    print("Шаг 1: Выполнение регистрации и логина")
    _register_and_login(driver, wait)
    print("Шаг 2: Клик по кнопке 'Выход' в личном кабинете")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGOUT_BUTTON))).click()
    print("Шаг 3: Ожидание перехода на страницу логина")
    wait.until(EC.url_contains("/login"))
    print("Шаг 4: Проверка текущего URL (страница логина)")
    assert "/login" in driver.current_url
    print("Выход: OK")
