import allure
from page.site import LoginPage

@allure.title("Проверка входа стандартного пользователя")
@allure.description("Проверяем, что пользователь введя логин и пароль перейдёт на страницу /inventory.html")
def test_successful_login(page):
    auth = LoginPage(page)
    auth.page_to_login()
    auth.fill_user("standard_user")
    auth.fill_pass("secret_sauce")
    auth.confirmation()
    assert auth.login_check()

@allure.title("Проверка входа пользователя с неверным паролем")
@allure.description("Проверяем, что пользователь введя верный логин и неверный пароль, не пройдёт дальше")
def test_incorrect_password(page):
    auth = LoginPage(page)
    auth.page_to_login()
    auth.fill_user("standard_user")
    auth.fill_pass("123123")
    auth.confirmation()
    msg = auth.error_output()
    assert "do not match" in msg.lower()

@allure.title("Проверка входа заблокированного пользователя")
@allure.description("Проверяем, что заблокированный пользователь введя свой логин и пароль не пройдёт авторизацию")
def test_blocked_user(page):
    auth = LoginPage(page)
    auth.page_to_login()
    auth.fill_user("locked_out_user")
    auth.fill_pass("secret_sauce")
    auth.confirmation()
    msg = auth.error_output()
    assert "locked out" in msg.lower()

@allure.title("Проверка пустого ввода")
@allure.description("Проверяем, что нельзя оставить поля пустыми")
def test_empty_fields(page):
    auth = LoginPage(page)
    auth.page_to_login()
    auth.confirmation()
    msg = auth.error_output()
    assert "Username is required" in msg

@allure.title("Проверка пользователя с задержкой загрузки страницы")
@allure.description("Проверяем, что страница загружается даже при искусственных задержках (performance_glitch_user)")
def test_login_with_waiting(page):
    auth = LoginPage(page)
    auth.page_to_login()
    auth.fill_user("performance_glitch_user")
    auth.fill_pass("secret_sauce")
    auth.confirmation()
    page.wait_for_url("**/inventory.html", timeout=20000)