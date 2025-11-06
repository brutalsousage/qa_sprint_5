from selenium.webdriver.common.by import By

class MainPage:
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")  # XPath: кнопка "Войти в аккаунт" на главной (по тексту)
    ORDER_BUTTON_MAIN = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")  # XPath: кнопка "Оформить заказ" (по тексту)
    PERSONAL_CABINET_BUTTON_MAIN = (By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText') and text()='Личный Кабинет']")  # XPath: ссылка "Личный кабинет" (по href)
    LOGO_STELLAR = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']")  # XPath: логотип Stellar Burgers

class LoginPage:
    EMAIL_INPUT_LOGIN = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # XPath: поле Email
    PASSWORD_INPUT_LOGIN = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # XPath: поле Password
    LOGIN_BUTTON_LOGIN = (By.XPATH, "//button[text()='Войти']")  # XPath: кнопка "Войти" (по тексту)
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")  # XPath: ссылка "Восстановить пароль" (по тексту)
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")  # XPath: ссылка "Зарегистрироваться" (по тексту)

class RegisterPage:
    REGISTER_NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  # XPATH: поле Имя
    REGISTER_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # XPATH: поле Email
    REGISTER_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # XPATH: поле Пароль
    REGISTER_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")  # XPath: кнопка "Зарегистрироваться" (по тексту)
    REGISTER_ERROR_MESSAGE = (By.XPATH, "//p[text()='Некорректный пароль']")  # XPath: ошибка "Некорректный пароль" (по тексту)
    REGISTER_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # XPath: ссылка "Войти" (по тексту)

class ForgotPasswordPage:
    FORGOT_PASSWORD_EMAIL_INPUT = (By.XPATH, "//input[@name='email']")  # XPath: поле Email (по атрибуту name)
    FORGOT_PASSWORD_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Восстановить']")  # XPath: кнопка "Восстановить" (по тексту)
    FORGOT_PASSWORD_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # XPath: ссылка "Войти" (по тексту)

class AccountPage:
    PERSONAL_CABINET_TITLE = (By.XPATH, "//p[text()='В этом разделе вы можете изменить свои персональные данные']")  # XPath: текст на странице профиля (по тексту)
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")  # XPath: кнопка "Выход" (по тексту)
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")  # XPath: ссылка "Конструктор" (по тексту)

class ConstructorPage:
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")  # Ищет любой <span> с текстом "Булки"
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")  # Ищет любой <span> с текстом "Соусы"
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']") 
    BUNS_TEXT = (By.XPATH, "//h2[text()='Булки']")  # XPATH: текст "Булки", после клика на соответствующую кнопку (по тексту)
    SAUCES_TEXT = (By.XPATH, "//h2[text()='Соусы']")  # XPATH: текст "Соусы", после клика на соответствующую кнопку (по тексту)
    FILLINGS_TEXT = (By.XPATH, "//h2[text()='Начинки']")  # XPATH: текст "Начинки", после клика на соответствующую кнопку (по тексту)
