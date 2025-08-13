import allure
from data import main_page_url


class TestMainPage:


    @allure.title("Переход в Конструктор по кнопке")
    def test_go_to_constructor(self, main_page):
        main_page.go_to_url(main_page_url)
        assert main_page.check_go_to_constructor() == True


    @allure.title("Переход в Ленту заказов по кнопке")
    def test_go_to_orders_feed(self, main_page):
        main_page.go_to_url(main_page_url)
        assert main_page.check_go_to_orders_feed() == True


    @allure.title("Открытие деталей ингредиента при нажатии на ингредиент")
    def test_appearance_window_with_ingredient_details(self, main_page):
        main_page.go_to_url(main_page_url)
        assert main_page.check_appearance_window_with_ingredient_details() == True


    @allure.title("Закрытие деталей ингредиента по крестику")
    def test_close_ingredient_details(self, main_page):
        main_page.go_to_url(main_page_url)
        assert main_page.check_close_window_after_click() == True


    @allure.title("Увеличение счётчика ингредиента в заказ")
    def test_increase_ingredient_counter(self, main_page):
        main_page.go_to_url(main_page_url)
        counter_of_ingredient, counter_of_ingredient_after_adding = main_page.check_increase_counter_after_adding_ingredient()
        assert counter_of_ingredient, counter_of_ingredient_after_adding == ('0', '2')


    @allure.title("Оформление заказа после логина")
    def test_create_order_after_login(self, login_user, main_page):
        order_number, status_of_order = main_page.create_order()
        expected_status = 'Ваш заказ начали готовить'
        assert status_of_order == expected_status


    @allure.title("Открытие деталей заказа при нажатии на заказ")
    def test_open_order_details(self, main_page):
        main_page.go_to_url(main_page_url)
        assert main_page.check_appearance_window_with_order_details() == True


    @allure.title("Отображение истории заказов пользователя в «Лента заказов»")
    def test_user_orders_in_feed(self, login_user, main_page):
        assert main_page.check_created_order_in_orders_feed() == True


    @allure.title("Появление заказа в разделе «В работе» после его оформления")
    def test_order_appears_in_work_section(self, login_user, main_page):
        assert main_page.check_new_order_number_appears_in_work_section() == True


    @allure.title("Увеличение счётчика «Выполнено за всё время» после создания заказа")
    def test_increase_done_counter_all_time(self, login_user, main_page):
        counter_for_all_time, counter_after_create_order = main_page.check_increase_counter_done_for_all_time()
        assert counter_after_create_order > counter_for_all_time


    @allure.title("Увеличение счётчика «Выполнено за всё сегодня» после создания заказа")
    def test_increase_done_counter_today(self, login_user, main_page):
        counter_for_today, counter_after_create_order = main_page.check_increase_counter_done_for_today()
        assert counter_after_create_order > counter_for_today