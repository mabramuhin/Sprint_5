from selenium.webdriver.common.by import By

class RegistrationLocators:
    popup_form = (By.CLASS_NAME, "popUp_shell__LuyqR")
    email_field = (By.NAME, "email")
    pass_field = (By.NAME, "password")
    submit_pass_field = (By.NAME, "submitPassword")
    registration_button = (By.XPATH, "//button[text() = 'Создать аккаунт']")
    email_field_div = (By.XPATH, "//input[@name='email']/parent::div")
    pass_field_div = (By.XPATH, "//input[@name='password']/parent::div")
    submit_pass_field_div = (By.XPATH, "//input[@name='submitPassword']/parent::div")
    error_span = (By.XPATH, "//span[@class='input_span__yWPqB' and text() = 'Ошибка']")

class AuthorizationLocators:
    popup_form = (By.CLASS_NAME, "popUp_shell__LuyqR")
    popup_header = (By.CLASS_NAME, "h1")
    email_field = (By.NAME, "email")
    pass_field = (By.NAME, "password")
    login_button = (By.XPATH, "//button[text() = 'Войти']")
    go_to_registration_button = (By.XPATH, "//button[text() = 'Нет аккаунта']")

class BasePageLocators:
    go_to_login_button = (By.XPATH, "//button[text() = 'Вход и регистрация']")
    post_ad_button = (By.XPATH, "//button[text() = 'Разместить объявление']")
    username_label = (By.CLASS_NAME, "profileText.name")
    avatar_svg = (By.CLASS_NAME, "svgSmall")
    logout_button = (By.CLASS_NAME, "btnSmall")

class PostAdLocators:
    name_field = (By.NAME, "name")
    description_field = (By.XPATH, "//textarea[@name='description']")
    cost_field = (By.NAME, "price")
    category_dropdown_arrow = (By.XPATH, "//input[@name='category']/parent::div/button")
    city_dropdown_arrow = (By.XPATH, "//input[@name='city']/parent::div/button")
    dropdown_options = (By.XPATH, "//div[contains(@class,'dropDownMenu_options')]/button")
    condition_radiobuttons = (By.XPATH, "//div[contains(@class,'radioUnput_input')]")
    post_button = (By.XPATH, "//button[text()='Опубликовать']")


class ProfileLocators:
    pagination_right_arrow = (By.CLASS_NAME, "arrowButton--right")
    last_card_name_label = (By.XPATH, "(//div[@class='card'])[last()]//div[@class='about']/h2")
    page_label = (By.XPATH, "//div[@class='pagination_shell__c6Llq']/p[@class='spanGlobal']")