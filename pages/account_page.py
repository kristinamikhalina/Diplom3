import allure
from data import user_email
from pages.base_page import BasePage
from locators.user_page_locators import UserPageLocators

class AccountPage(BasePage):

    @allure.step("Проверить видимость текста «Восстановление пароля» после нажатия на кнопку «Восстановить пароль»")
    def click_to_recover_button_for_recover_password(self):
        self.click_element(UserPageLocators.RECOVER_PASSWORD_BUTTON)
        return self.check_displaying_of_element(UserPageLocators.TITLE_RECOVER_PASSWORD)

    @allure.step("Проверить видимость надписи «Введите код из письма» после email в поле 'email' и клику по кнопке «Войти»")
    def enter_email_to_recover_password(self):
        self.click_element(UserPageLocators.RECOVER_PASSWORD_BUTTON)
        self.add_text_to_element(UserPageLocators.EMAIL_FIELD, user_email)
        self.click_element(UserPageLocators.RECOVER_LOCATOR)
        self.find_element_with_wait(UserPageLocators.ENTER_CODE_FROM_EMAIL)
        return self.check_displaying_of_element(UserPageLocators.ENTER_CODE_FROM_EMAIL)

    @allure.step("Проверка активности поля email после нажатия кнопки 'показать/скрыть пароль'")
    def check_active_email_field(self):
        self.click_element(UserPageLocators.EYE_NOT_ACTIVE)
        self.find_element_with_wait(UserPageLocators.FIELD_ACTIVE)
        return self.check_displaying_of_element(UserPageLocators.FIELD_ACTIVE)

    @allure.step("Проверить переход в «Личный кабинет» по клику на надпись личного кабинета")
    def check_go_to_personal_account(self):
        self.click_element(UserPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.find_element_with_wait(UserPageLocators.TITLE_PROFILE)
        return self.check_displaying_of_element(UserPageLocators.TITLE_PROFILE)

    @allure.step("Логин пользователя")
    def login_user_to_account(self, email, password):
        self.add_text_to_element(UserPageLocators.EMAIL_FIELD, email)
        self.add_text_to_element(UserPageLocators.PASSWORD_FIELD, password)
        self.click_element(UserPageLocators.ENTER_BUTTON)
        self.find_element_with_wait(UserPageLocators.COLLECT_BURGER)

    @allure.step("Проверка перехода в раздел «История заказов» по клику")
    def check_go_to_orders_history(self):
        self.click_element(UserPageLocators.ORDER_HISTORY_BUTTON)
        return self.check_displaying_of_element(UserPageLocators.ORDER_HISTORY_BUTTON_ACTIVE)

    @allure.step("Проверка выхода из аккаунта по клику на «Выход»")
    def click_to_exit(self):
        self.click_element(UserPageLocators.EXIT_BUTTON)
        self.find_element_with_wait(UserPageLocators.TITLE_ENTER)
        return self.check_displaying_of_element(UserPageLocators.TITLE_ENTER)
