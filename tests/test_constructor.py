import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from locators import (
    LOGIN_BUTTON_MAIN, REGISTER_LINK, EMAIL_INPUT_LOGIN, PASSWORD_INPUT_LOGIN, LOGIN_BUTTON_LOGIN,
    REGISTER_NAME_INPUT, REGISTER_EMAIL_INPUT, REGISTER_PASSWORD_INPUT, REGISTER_SUBMIT_BUTTON,
    CONSTRUCTOR_BUTTON, LOGO_STELLAR, BUNS_TAB, SAUCES_TAB, FILLINGS_TAB, PERSONAL_CABINET_BUTTON_MAIN, 
    SAUCES_TEXT, BUNS_TEXT, FILLINGS_TEXT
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
    wait.until(EC.element_to_be_clickable((By.XPATH, PASSWORD_INPUT_LOGIN))).send_keys(password)
    print("Шаг 8: Отправка формы логина")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_LOGIN))).click()
    print("Шаг 9: Переход в личный кабинет")
    wait.until(EC.element_to_be_clickable((By.XPATH, PERSONAL_CABINET_BUTTON_MAIN))).click()
    print("Шаг 10: Ожидание перехода в личный кабинет")
    wait.until(EC.url_contains("/account/profile"))
    print("Шаг 11: Проверка URL")
    assert "/account/profile" in driver.current_url
    return email, password

def test_transition_from_lc_to_constructor(driver):
    driver, wait = driver
    print("Шаг 1: Выполнение регистрации и логина")
    _register_and_login(driver, wait)
    print("Шаг 2: Клик по кнопке 'Конструктор'")
    wait.until(EC.element_to_be_clickable((By.XPATH, CONSTRUCTOR_BUTTON))).click()
    print("Шаг 3: Ожидание перехода на главную страницу")
    wait.until(EC.url_contains("/"))
    print("Шаг 4: Проверка текущего URL")
    assert driver.current_url == "https://stellarburgers.education-services.ru/"
    print("Переход по 'Конструктор': OK")

def test_transition_from_lc_to_constructor_via_logo(driver):
    driver, wait = driver
    print("Шаг 1: Выполнение регистрации и логина")
    _register_and_login(driver, wait)
    print("Шаг 2: Клик по логотипу Stellar")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGO_STELLAR))).click()
    print("Шаг 3: Ожидание перехода на главную страницу")
    wait.until(EC.url_contains("/"))
    print("Шаг 4: Проверка текущего URL")
    assert driver.current_url == "https://stellarburgers.education-services.ru/"
    print("Переход по логотипу: OK")

def test_constructor_tabs(driver):
    driver, wait = driver
    print("Шаг 1: Выполнение регистрации и логина")
    _register_and_login(driver, wait)
    print("Шаг 2: Клик по кнопке 'Конструктор' для перехода на главную")
    wait.until(EC.element_to_be_clickable((By.XPATH, CONSTRUCTOR_BUTTON))).click()
    print("Шаг 3: Клик по вкладке 'Соусы'")
    wait.until(EC.element_to_be_clickable((By.XPATH, SAUCES_TAB))).click()
    wait.until(EC.visibility_of_element_located((By.XPATH, SAUCES_TEXT)))
    print("Вкладка 'Соусы': OK")
    print("Шаг 4: Клик по вкладке 'Начинки'")
    wait.until(EC.element_to_be_clickable((By.XPATH, FILLINGS_TAB))).click()
    wait.until(EC.visibility_of_element_located((By.XPATH, FILLINGS_TEXT)))
    print("Вкладка 'Начинки': OK")
    print("Шаг 5: Клик по вкладке 'Булки'")
    wait.until(EC.element_to_be_clickable((By.XPATH, BUNS_TAB))).click()
    wait.until(EC.visibility_of_element_located((By.XPATH, BUNS_TEXT)))
    print("Вкладка 'Булки': OK")