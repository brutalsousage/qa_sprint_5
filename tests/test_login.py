import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from locators import (
    LOGIN_BUTTON_MAIN, PERSONAL_CABINET_BUTTON_MAIN, REGISTER_LINK, FORGOT_PASSWORD_LINK,
    EMAIL_INPUT_LOGIN, PASSWORD_INPUT_LOGIN, LOGIN_BUTTON_LOGIN, REGISTER_LOGIN_LINK, FORGOT_PASSWORD_LOGIN_LINK,
    REGISTER_NAME_INPUT, REGISTER_EMAIL_INPUT, REGISTER_PASSWORD_INPUT, REGISTER_SUBMIT_BUTTON
)
from generators import generate_credentials

def _register_new_account(driver, wait):
    email, password, name = generate_credentials()
    print('Регистрация')
    print("Шаг 1: Клик на кнопку \"Войти\" на главной")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_MAIN))).click()
    print("Шаг 2: Клик на ссылку \"Зарегистрироваться\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_LINK))).click()
    print(f"Шаг 3: Ввод имени: {name}")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_NAME_INPUT))).send_keys(name)
    print(f"Шаг 4: Ввод email: {email}")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_EMAIL_INPUT))).send_keys(email)
    print("Шаг 5: Ввод пароля")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_PASSWORD_INPUT))).send_keys(password)
    print("Шаг 6: Клик на кнопку \"Зарегистрироваться\" (Отправить форму)")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_SUBMIT_BUTTON))).click()
    print("Шаг 7: Ожидание перехода на страницу входа")
    wait.until(EC.url_contains("/login"))
    print("Аккаунт успешно создан: OK.")
    return email, password

def test_login_from_main(driver):
    driver, wait = driver
    print("Запуск теста: Вход с главной страницы")
    email, password = _register_new_account(driver, wait)
    print("Шаг 1: Возврат на главную страницу")
    driver.get("https://stellarburgers.education-services.ru/")
    print("Шаг 2: Клик на кнопку \"Войти в аккаунт\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_MAIN))).click()
    print(f"Шаг 3: Ввод email: {email}")
    wait.until(EC.element_to_be_clickable((By.XPATH, EMAIL_INPUT_LOGIN))).send_keys(email)
    print("Шаг 4: Ввод пароля")
    wait.until(EC.element_to_be_clickable((By.XPATH, PASSWORD_INPUT_LOGIN))).send_keys(password)
    print("Шаг 5: Клик на кнопку \"Войти\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_LOGIN))).click()
    print("Шаг 6: Переход в личный кабинет")
    wait.until(EC.element_to_be_clickable((By.XPATH, PERSONAL_CABINET_BUTTON_MAIN))).click()
    print("Шаг 7: Ожидание перехода в личный кабинет")
    wait.until(EC.url_contains("/account/profile"))
    print("Шаг 8: Проверка URL")
    assert "/account/profile" in driver.current_url
    print("Результат: Вход с главной: OK")

def test_login_from_personal_cabinet_button(driver):
    driver, wait = driver
    print("Запуск теста: Вход через кнопку 'Личный кабинет'")
    email, password = _register_new_account(driver, wait)
    print("Шаг 1: Возврат на главную страницу")
    driver.get("https://stellarburgers.education-services.ru/")
    print("Шаг 2: Клик на кнопку \"Личный кабинет\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, PERSONAL_CABINET_BUTTON_MAIN))).click()
    print(f"Шаг 3: Ввод email: {email}")
    wait.until(EC.element_to_be_clickable((By.XPATH, EMAIL_INPUT_LOGIN))).send_keys(email)
    print("Шаг 4: Ввод пароля")
    wait.until(EC.element_to_be_clickable((By.XPATH, PASSWORD_INPUT_LOGIN))).send_keys(password)
    print("Шаг 5: Клик на кнопку \"Войти\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_LOGIN))).click()
    print("Шаг 6: Переход в личный кабинет")
    wait.until(EC.element_to_be_clickable((By.XPATH, PERSONAL_CABINET_BUTTON_MAIN))).click()
    print("Шаг 7: Ожидание перехода в личный кабинет")
    wait.until(EC.url_contains("/account/profile"))
    print("Шаг 8: Проверка URL")
    assert "/account/profile" in driver.current_url
    print("Результат: Вход через 'Личный кабинет': OK")

def test_login_from_register_page(driver):
    driver, wait = driver
    print("Запуск теста: Вход через страницу регистрации")
    email, password = _register_new_account(driver, wait)
    print("Шаг 1: Возврат на главную страницу")
    driver.get("https://stellarburgers.education-services.ru/")
    print("Шаг 2: Клик на кнопку \"Войти в аккаунт\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_MAIN))).click()
    print("Шаг 3: Клик на ссылку \"Зарегистрироваться\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_LINK))).click()
    print("Шаг 4: Клик на ссылку \"Войти\" на форме регистрации")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_LOGIN_LINK))).click()
    print(f"Шаг 5: Ввод email: {email}")
    wait.until(EC.element_to_be_clickable((By.XPATH, EMAIL_INPUT_LOGIN))).send_keys(email)
    print("Шаг 6: Ввод пароля")
    wait.until(EC.element_to_be_clickable((By.XPATH, PASSWORD_INPUT_LOGIN))).send_keys(password)
    print("Шаг 7: Клик на кнопку \"Войти\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_LOGIN))).click()
    print("Шаг 8: Переход в личный кабинет")
    wait.until(EC.element_to_be_clickable((By.XPATH, PERSONAL_CABINET_BUTTON_MAIN))).click()
    print("Шаг 9: Ожидание перехода в личный кабинет")
    wait.until(EC.url_contains("/account/profile"))
    print("Шаг 10: Проверка URL")
    assert "/account/profile" in driver.current_url
    print("Результат: Вход с register: OK")

def test_login_from_forgot_password_page(driver):
    driver, wait = driver
    print("Запуск теста: Вход через страницу восстановления пароля")
    email, password = _register_new_account(driver, wait)
    print("Шаг 1: Возврат на главную страницу")
    driver.get("https://stellarburgers.education-services.ru/")
    print("Шаг 2: Клик на кнопку \"Войти в аккаунт\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_MAIN))).click()
    print("Шаг 3: Клик на ссылку \"Восстановить пароль\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, FORGOT_PASSWORD_LINK))).click()
    print("Шаг 4: Клик на ссылку \"Войти\" на форме восстановления")
    wait.until(EC.element_to_be_clickable((By.XPATH, FORGOT_PASSWORD_LOGIN_LINK))).click()
    print(f"Шаг 5: Ввод email: {email}")
    wait.until(EC.element_to_be_clickable((By.XPATH, EMAIL_INPUT_LOGIN))).send_keys(email)
    print("Шаг 6: Ввод пароля")
    wait.until(EC.element_to_be_clickable((By.XPATH, PASSWORD_INPUT_LOGIN))).send_keys(password)
    print("Шаг 7: Клик на кнопку \"Войти\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_LOGIN))).click()
    print("Шаг 8: Переход в личный кабинет")
    wait.until(EC.element_to_be_clickable((By.XPATH, PERSONAL_CABINET_BUTTON_MAIN))).click()
    print("Шаг 9: Ожидание перехода в личный кабинет")
    wait.until(EC.url_contains("/account/profile"))
    print("Шаг 10: Проверка URL")
    assert "/account/profile" in driver.current_url
    print("Результат: Вход с forgot-password: OK")
