import allure
from data import login_page_url

class TestAccount:

    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_password_recovery(self, account_page):
        account_page.go_to_url(login_page_url)
        assert account_page.click_to_recover_button_for_recover_password() is True

    @allure.title("Восстановление пароля через ввод email")
    def test_recover_password_with_email(self, account_page):
        account_page.go_to_url(login_page_url)
        assert account_page.enter_email_to_recover_password() is True

    @allure.title("Подсветка поля пароля при переключении видимости")
    def test_highlight_password_field_toggle(self, account_page):
        account_page.go_to_url(login_page_url)
        assert account_page.check_active_email_field() is True

    @allure.title("Переход в личный кабинет")
    def test_go_to_personal_account(self, login_user, account_page):
        assert account_page.check_go_to_personal_account() is True

    @allure.title("Переход в раздел «История заказов»")
    def test_go_to_order_history(self, login_user, account_page):
        account_page.check_go_to_personal_account()
        assert account_page.check_go_to_orders_history() is True

    @allure.title("Выход из аккаунта")
    def test_logout(self, login_user, account_page):
        account_page.check_go_to_personal_account()
        assert account_page.click_to_exit() is True

