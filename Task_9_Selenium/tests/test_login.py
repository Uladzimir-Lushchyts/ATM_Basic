"""Tests for Login page"""


import pytest


from Task_9_Selenium.page_objects.landing_page import LandingPage
from Task_9_Selenium.page_objects.login_page import LoginPage


class TestLogin:
    @pytest.mark.parametrize("username,password", [
        ("standard_user", "secret_sauce"),
        ("performance_glitch_user", "secret_sauce")
    ])
    def test_user_can_login_w_valid_creds(self, driver_init, username, password):
        login_page = LoginPage(driver_init)
        landing_page = LandingPage(driver_init)

        login_page.login(username, password)
        assert landing_page.user_is_on_landing_page() == True


    @pytest.mark.parametrize("username,password, error_message", [

        # Login with empty Username
        ("", "secret_sauce", "Epic sadface: Username is required"),

        # Login with empty password
        ("standard_user", "", "Epic sadface: Password is required"),

        # Login with incorrect password
        ("secret_sauce", "12345",
         "Epic sadface: Username and password do not match any user in this service"),

        # Login with incorrect username
        ("non_existin_user", "secret_sauce",
         "Epic sadface: Username and password do not match any user in this service"),

        # Login with locked user
        ("locked_out_user", "secret_sauce",
         "Epic sadface: Sorry, this user has been locked out.")
    ])
    def test_user_cannot_login_with_empty_password(self, driver_init, username, password, error_message):
        login_page = LoginPage(driver_init)

        login_page.login(username, password)

        assert login_page.get_error_message() == error_message
