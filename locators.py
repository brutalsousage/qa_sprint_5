# Главная страница
LOGIN_BUTTON_MAIN = "//button[text()='Войти в аккаунт']"  # XPath: кнопка "Войти в аккаунт" на главной (по тексту)
ORDER_BUTTON_MAIN = "//button[text()='Оформить заказ']"  # XPath: кнопка "Оформить заказ" (по тексту)
PERSONAL_CABINET_BUTTON_MAIN = "//a[@href='/account']//p"  # XPath: ссылка "Личный кабинет" (по href)
LOGO_STELLAR = "/html/body/div/div/header/nav/div"  # XPath: логотип

# Страница входа (login)
EMAIL_INPUT_LOGIN = "//label[text()='Email']/following-sibling::input"  # XPath: поле Email
PASSWORD_INPUT_LOGIN = "//label[text()='Пароль']/following-sibling::input"  # XPath: поле Password
LOGIN_BUTTON_LOGIN = "//button[text()='Войти']"  # XPath: кнопка "Войти" (по тексту)
FORGOT_PASSWORD_LINK = "//a[text()='Восстановить пароль']"  # XPath: ссылка "Восстановить пароль" (по тексту)
REGISTER_LINK = "//a[text()='Зарегистрироваться']"  # XPath: ссылка "Зарегистрироваться" (по тексту)

# Страница регистрации (register)
REGISTER_NAME_INPUT = "//label[text()='Имя']/following-sibling::input"# XPATH: поле Имя
REGISTER_EMAIL_INPUT = "//label[text()='Email']/following-sibling::input" # XPATH: поле Email
REGISTER_PASSWORD_INPUT = "//label[text()='Пароль']/following-sibling::input"# XPATH: поле Пароль
REGISTER_SUBMIT_BUTTON = "//button[text()='Зарегистрироваться']"  # XPath: кнопка "Зарегистрироваться" (по тексту)
REGISTER_ERROR_MESSAGE = "//p[text()='Некорректный пароль']"  # XPath: ошибка "Некорректный пароль" (по тексту)
REGISTER_LOGIN_LINK = "//a[text()='Войти']"  # XPath: ссылка "Войти" (по тексту)

# Страница восстановления пароля (forgot-password)
FORGOT_PASSWORD_EMAIL_INPUT = "//input[@name='email']"  # XPath: поле Email (по атрибуту name)
FORGOT_PASSWORD_SUBMIT_BUTTON = "//button[text()='Восстановить']"  # XPath: кнопка "Восстановить" (по тексту)
FORGOT_PASSWORD_LOGIN_LINK = "//a[text()='Войти']"  # XPath: ссылка "Войти" (по тексту)

# Личный кабинет (account)
PERSONAL_CABINET_TITLE = "//p[text()='В этом разделе вы можете изменить свои персональные данные']"  # XPath: текст на странице профиля (по тексту)
LOGOUT_BUTTON = "//button[text()='Выход']"  # XPath: кнопка "Выход" (по тексту)
CONSTRUCTOR_BUTTON = "//p[text()='Конструктор']"  # XPath: ссылка "Конструктор" (по тексту)

# Конструктор (после перехода из ЛК или по логотипу)
BUNS_TAB = "/html/body/div/div/main/section[1]/div[1]/div[1]/span"  # XPath: вкладка "Булки"
SAUCES_TAB = "/html/body/div/div/main/section[1]/div[1]/div[2]/span"  # XPath: вкладка "Соусы"
FILLINGS_TAB = "/html/body/div/div/main/section[1]/div[1]/div[3]/span"  # XPath: вкладка "Начинки"

BUNS_TEXT = "//h2[text()='Булки']" # XPATH: текст "Булки", после клика на соответствующую кнопку (по тексту)
SAUCES_TEXT = "//h2[text()='Соусы']" # XPATH: текст "Соусы", после клика на соответствующую кнопку (по тексту)
FILLINGS_TEXT = "//h2[text()='Начинки']" # XPATH: текст "Начинки", после клика на соответствующую кнопку (по тексту)