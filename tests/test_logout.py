from utils.constants import REGISTERED_EMAIL, DEFAULT_PASSWORD
from utils.locators import BasePageLocators, AuthorizationLocators
from selenium.webdriver.support import expected_conditions as EC


class TestLogout:
    # Тест-кейс "Logout пользователя"
    def test_logout_authorized_user_success(self, driver, wait, authorized_user):
        driver.find_element(*BasePageLocators.logout_button).click()

        assert wait.until(EC.invisibility_of_element_located(BasePageLocators.avatar_svg))
        assert wait.until(EC.invisibility_of_element_located(BasePageLocators.username_label))
        assert wait.until(EC.visibility_of_element_located(BasePageLocators.go_to_login_button))
