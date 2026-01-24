from utils.constants import DEFAULT_USERNAME, REGISTERED_EMAIL, DEFAULT_PASSWORD
from utils.locators import AuthorizationLocators, BasePageLocators
from selenium.webdriver.support import expected_conditions as EC

class TestAuthorization:
    # Тест-кейс "Login пользователя"
    def test_login_valid_credentials_success(self, driver, wait):
        driver.find_element(*BasePageLocators.go_to_login_button).click()

        wait.until(EC.visibility_of_element_located(AuthorizationLocators.email_field)).send_keys(REGISTERED_EMAIL)
        driver.find_element(*AuthorizationLocators.pass_field).send_keys(DEFAULT_PASSWORD)
        driver.find_element(*AuthorizationLocators.login_button).click()

        actual_username = wait.until(EC.visibility_of_element_located(BasePageLocators.username_label)).text
        actual_avatar = driver.find_element(*BasePageLocators.avatar_svg)

        assert wait.until(EC.invisibility_of_element_located(AuthorizationLocators.popup_form))
        assert DEFAULT_USERNAME in actual_username
        assert actual_avatar.is_displayed()
