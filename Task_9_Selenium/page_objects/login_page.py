"""Login Page Object"""


from Task_9_Selenium.locators.locators import Locators
from Task_9_Selenium.page_objects.base_page import BasePage
from Task_9_Selenium.page_objects.landing_page import LandingPage


class LoginPage(BasePage):
    def open_login_page(self):
        self.open("https://www.saucedemo.com/")


    def enter_username_field(self, username: str):
        self.type_text(Locators.LOGIN_USERNAME_FIELD, username)


    def enter_password_field(self, password: str):
        self.type_text(Locators.LOGIN_PASSWORD_FIELD, password)


    def click_login_button(self):
        self.find(Locators.LOGIN_BUTTON).click()


    def login(self, username: str, password: str):
        self.open_login_page()
        self.enter_username_field(username)
        self.enter_password_field(password)
        self.click_login_button()

        return LandingPage(self.driver)


    def get_error_message(self):
        return self.find(Locators.LOGIN_ERROR_MESSAGE).text
