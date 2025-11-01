import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from locators import (
    LOGIN_BUTTON_MAIN, REGISTER_LINK,
    REGISTER_NAME_INPUT, REGISTER_EMAIL_INPUT, REGISTER_PASSWORD_INPUT, REGISTER_SUBMIT_BUTTON, REGISTER_ERROR_MESSAGE
)
from generators import generate_credentials

def test_successful_registration(driver):
    driver, wait = driver
    email, password, name = generate_credentials()
    print("Шаг 1: Клик по кнопке входа")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_MAIN))).click()
    print("Шаг 2: Клик по ссылке регистрации")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_LINK))).click()
    print("Шаг 3: Ввод имени")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_NAME_INPUT))).send_keys(name)
    print("Шаг 4: Ожидание поля email")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_EMAIL_INPUT))).send_keys(email)
    print("Шаг 5: Ожидание поля Пароль")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_PASSWORD_INPUT))).send_keys(password)
    print("Шаг 6: Клик на кнопку реги")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_SUBMIT_BUTTON))).click()
    print("Шаг 7: Тест достиг /login")
    wait.until(EC.url_contains("/login"))
    assert "/login" in driver.current_url
    print("Успешная регистрация: OK")

def test_short_password_error(driver):
    driver, wait = driver
    email, password, name = generate_credentials()
    short_password = "123"
    print("Шаг 1: Клик на кнопку \"Войти\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_MAIN))).click()
    print("Шаг 2: Клик на ссылку \"Зарегистрироваться\"")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_LINK))).click()
    print(f"Шаг 3: Ввод имени: {name}")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_NAME_INPUT))).send_keys(name)
    print(f"Шаг 4: Ввод email: {email}")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_EMAIL_INPUT))).send_keys(email)
    print("Шаг 5: Ввод короткого пароля")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_PASSWORD_INPUT))).send_keys(short_password)
    print("Шаг 6: Клик на кнопку \"Зарегистрироваться\" (Отправить форму)")
    wait.until(EC.element_to_be_clickable((By.XPATH, REGISTER_SUBMIT_BUTTON))).click()
    print("Шаг 7: Ожидание появления сообщения об ошибке")
    error = wait.until(EC.visibility_of_element_located((By.XPATH, REGISTER_ERROR_MESSAGE)))
    print("Шаг 8: Проверка текста ошибки")
    assert "Некорректный пароль" in error.text
    print("Ошибка короткого пароля: OK")
