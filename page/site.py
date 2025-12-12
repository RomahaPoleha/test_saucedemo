class LoginPage:
    def __init__(self, saucedemo_page):
        self.saucedemo_page = saucedemo_page

    def page_to_login(self):
        self.saucedemo_page.goto("https://www.saucedemo.com")

    def fill_user(self, name):
        self.saucedemo_page.fill("#user-name", name)

    def fill_pass(self, password):
        self.saucedemo_page.fill("#password", password)

    def confirmation(self):
        self.saucedemo_page.click("#login-button")

    def error_output(self):
        return self.saucedemo_page.text_content("[data-test='error']")

    def login_check(self):
        return "/inventory.html" in self.saucedemo_page.url