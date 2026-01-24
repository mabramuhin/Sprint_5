import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from utils.constants import BASE_URL, REGISTERED_EMAIL, DEFAULT_PASSWORD
from utils.locators import BasePageLocators, AuthorizationLocators
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)

@pytest.fixture
def authorized_user(driver, wait):
    driver.find_element(*BasePageLocators.go_to_login_button).click()
    wait.until(EC.visibility_of_element_located(AuthorizationLocators.email_field)).send_keys(REGISTERED_EMAIL)
    driver.find_element(*AuthorizationLocators.pass_field).send_keys(DEFAULT_PASSWORD)
    driver.find_element(*AuthorizationLocators.login_button).click()
    wait.until(EC.element_to_be_clickable(BasePageLocators.logout_button))
