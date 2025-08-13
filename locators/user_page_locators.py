from selenium.webdriver.common.by import By

class UserPageLocators:
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[contains(text(),'Личный Кабинет')]")
    RECOVER_PASSWORD_BUTTON = (By.XPATH, "//a[contains(text(),'Восстановить пароль')]")
    TITLE_RECOVER_PASSWORD = (By.XPATH, "//h2[contains(text(),'Восстановление пароля')]")
    EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::*")
    RECOVER_LOCATOR = (By.XPATH, "//button[contains(text(),'Восстановить')]")
    PASSWORD_FIELD = (By.XPATH, "//input[@name='Пароль']")
    REGISTER_BUTTON = (By.XPATH, "//a[contains(text(),'Зарегистрироваться')]")




    EYE_NOT_ACTIVE = (By.XPATH, "//*[name()='path' and contains(@d,'M12 4C14.0')]")
    FIELD_ACTIVE = (By.XPATH,"//div[@class='input pr-6 pl-6 input_type_text input_size_default input_status_active']")
    TITLE_PROFILE = (By.XPATH, "//a[contains(text(),'Профиль')]")
    ENTER_BUTTON = (By.XPATH, "//button[contains(text(),'Войти')]")

    ENTER_CODE_FROM_EMAIL = (By.XPATH, "//label[contains(text(),'Введите код из письма')]")
    NAME_FIELD = (By.XPATH, "//input[@name='name']")
    REGISTER_BUTTON_FOOTER = (By.XPATH, "//button[contains(text(),'Зарегистрироваться')]")
    ENTER_AFTER_REGISTRATION_BUTTON = (By.XPATH, "//a[contains(text(),'Войти')]")
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[contains(text(),'История заказов')]")
    ORDER_HISTORY_BUTTON_ACTIVE = (By.XPATH, '//a[contains(@class, "Account_link_active")]')
    EXIT_BUTTON = (By.XPATH, "//button[contains(text(),'Выход')]")
    COLLECT_BURGER = (By.XPATH, "//h1[contains(text(),'Соберите бургер')]")
    OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")
    TITLE_ENTER = (By.XPATH, "//h2[contains(text(),'Вход')]")
