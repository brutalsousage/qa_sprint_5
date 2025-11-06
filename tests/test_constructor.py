import pytest
from urls import BASE_URL
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPage, ConstructorPage, AccountPage
from conftest import RegisterMethod, LoginMethod

def test_transition_from_lc_to_constructor_via_logo(driver, wait):
    email, password = RegisterMethod._register(driver, wait)
    LoginMethod._login(driver, wait, email, password)
    wait.until(EC.element_to_be_clickable(MainPage.PERSONAL_CABINET_BUTTON_MAIN)).click()
    wait.until(EC.url_contains("/account/profile"))
    assert "/account/profile" in driver.current_url
    wait.until(EC.visibility_of_element_located(AccountPage.PERSONAL_CABINET_TITLE))
    wait.until(EC.element_to_be_clickable(MainPage.LOGO_STELLAR)).click()
    wait.until(EC.url_contains("/"))
    assert "/" in driver.current_url

@pytest.mark.parametrize("tab_locator, text_locator, tab_name", [
    (ConstructorPage.BUNS_TAB, ConstructorPage.BUNS_TEXT, "Булки"),
    (ConstructorPage.FILLINGS_TAB, ConstructorPage.FILLINGS_TEXT, "Начинки"),
    (ConstructorPage.SAUCES_TAB, ConstructorPage.SAUCES_TEXT, "Соусы"),
])
def test_constructor_tabs(driver, wait, tab_locator, text_locator, tab_name):
    element = wait.until(EC.element_to_be_clickable(tab_locator))
    driver.execute_script("arguments[0].click();", element)
    expected_text = wait.until(EC.visibility_of_element_located(text_locator))
    assert expected_text.text == tab_name