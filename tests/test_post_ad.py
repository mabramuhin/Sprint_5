import random
from datetime import datetime
from utils.constants import REGISTERED_EMAIL, DEFAULT_PASSWORD, PROFILE_URL
from utils.locators import BasePageLocators, AuthorizationLocators, PostAdLocators, ProfileLocators
from selenium.webdriver.support import expected_conditions as EC


class TestPostAd:
    # Тест-кейс "Создание объявления неавторизованным пользователем"
    def test_post_ad_by_unauthorized_user_go_to_authorize(self, driver, wait):
        driver.find_element(*BasePageLocators.post_ad_button).click()
        authorization_popup = wait.until(EC.visibility_of_element_located(AuthorizationLocators.popup_form))

        expected_header = "Чтобы разместить объявление, авторизуйтесь"
        actual_header = authorization_popup.find_element(*AuthorizationLocators.popup_header).text

        assert authorization_popup.is_displayed()
        assert actual_header == expected_header

    # Тест-кейс "Создание объявления авторизованным пользователем"
    def test_create_ad_by_authorized_user_success(self, driver, wait, authorized_user):
        driver.find_element(*BasePageLocators.post_ad_button).click()

        expected_last_card_name = datetime.now().strftime("%Y%m%d%H%M%S")
        driver.find_element(*PostAdLocators.name_field).send_keys(expected_last_card_name)
        driver.find_element(*PostAdLocators.description_field).send_keys("Эта карточка создана с помощью АТ")
        driver.find_element(*PostAdLocators.cost_field).send_keys(random.randint(100, 10000))

        driver.find_element(*PostAdLocators.category_dropdown_arrow).click()
        category_options = wait.until(EC.presence_of_all_elements_located(PostAdLocators.dropdown_options))
        random.choice(category_options).click()

        driver.find_element(*PostAdLocators.city_dropdown_arrow).click()
        category_options = wait.until(EC.presence_of_all_elements_located(PostAdLocators.dropdown_options))
        random.choice(category_options).click()

        condition_radiobuttons = driver.find_elements(*PostAdLocators.condition_radiobuttons)
        random.choice(condition_radiobuttons).click()

        driver.find_element(*PostAdLocators.post_button).click()
        driver.get(PROFILE_URL)
        wait.until(EC.visibility_of_element_located(ProfileLocators.last_card_name_label))

        while True:
            right_arrow = wait.until(EC.presence_of_element_located(ProfileLocators.pagination_right_arrow))
            if right_arrow.get_attribute("disabled") is not None:
                break
            current_text = driver.find_element(*ProfileLocators.page_label).text
            right_arrow.click()
            wait.until(lambda d: d.find_element(*ProfileLocators.page_label).text != current_text)

        assert wait.until(lambda d: d.find_element(*ProfileLocators.last_card_name_label).text == expected_last_card_name)
