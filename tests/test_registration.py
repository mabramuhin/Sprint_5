from datetime import datetime
from selenium.webdriver.support import expected_conditions as EC
from utils.constants import DEFAULT_USERNAME, REGISTERED_EMAIL, DEFAULT_PASSWORD
from utils.locators import BasePageLocators, AuthorizationLocators, RegistrationLocators

#Функция для регистрации пользователя
def register_user(driver, wait, email, password):
    driver.find_element(*BasePageLocators.go_to_login_button).click()
    wait.until(EC.element_to_be_clickable(AuthorizationLocators.go_to_registration_button)).click()

    wait.until(EC.visibility_of_element_located(RegistrationLocators.email_field)).send_keys(email)
    driver.find_element(*RegistrationLocators.pass_field).send_keys(password)
    driver.find_element(*RegistrationLocators.submit_pass_field).send_keys(password)
    driver.find_element(*RegistrationLocators.registration_button).click()

class TestRegistration:
    # Тест-кейс "Регистрация пользователя"
    def test_registration_valid_credentials_success(self, driver, wait):
        email = datetime.now().strftime("%Y%m%d%H%M%S") + "@test.ru"
        register_user(driver, wait, email, DEFAULT_PASSWORD)
        actual_username = wait.until(EC.visibility_of_element_located(BasePageLocators.username_label)).text
        actual_avatar = driver.find_element(*BasePageLocators.avatar_svg)

        assert wait.until(EC.invisibility_of_element_located(RegistrationLocators.popup_form))
        assert DEFAULT_USERNAME in actual_username
        assert actual_avatar.is_displayed()

    # Тест-кейс "Регистрация пользователя c email не по маске  *******@*******.***"
    def test_registration_wrong_email_mask_error(self, driver, wait):
        register_user(driver, wait, "test", DEFAULT_PASSWORD)

        error_span = wait.until(EC.visibility_of_element_located(RegistrationLocators.error_span))
        actual_email_field_div_class = driver.find_element(*RegistrationLocators.email_field_div).get_attribute("class")
        actual_pass_field_div_class = driver.find_element(*RegistrationLocators.pass_field_div).get_attribute("class")
        actual_submit_pass_field_div_class = driver.find_element(*RegistrationLocators.submit_pass_field_div).get_attribute("class")

        assert actual_email_field_div_class == actual_pass_field_div_class == actual_submit_pass_field_div_class == "input_inputError__fLUP9"
        assert error_span.is_displayed()

    # Тест-кейс "Регистрация уже существующего пользователя"
    def test_registration_duplicate_user_error(self, driver, wait):
        register_user(driver, wait, REGISTERED_EMAIL, DEFAULT_PASSWORD)

        error_span = wait.until(EC.visibility_of_element_located(RegistrationLocators.error_span))
        actual_email_field_div_class = driver.find_element(*RegistrationLocators.email_field_div).get_attribute("class")
        actual_pass_field_div_class = driver.find_element(*RegistrationLocators.pass_field_div).get_attribute("class")
        actual_submit_pass_field_div_class = driver.find_element(*RegistrationLocators.submit_pass_field_div).get_attribute("class")

        assert actual_email_field_div_class == actual_pass_field_div_class == actual_submit_pass_field_div_class == "input_inputError__fLUP9"
        assert error_span.is_displayed()
