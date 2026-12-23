"""Tests for Checkout process"""


import pytest


from Task_9_Selenium.page_objects.login_page import LoginPage


class TestCheckout:

    @pytest.fixture
    def logged_in_app(self, driver_init):
        login_page = LoginPage(driver_init)
        return login_page.login("standard_user", "secret_sauce")


    @pytest.mark.parametrize("item", [
        "Sauce Labs Backpack"
    ])
    def test_add_item_to_cart(self, driver_init, logged_in_app, item):
        item_added = logged_in_app.add_item_to_cart(item)

        if item_added:
            assert logged_in_app.check_item_has_remove_button(item) == True
            cart_page = logged_in_app.navigate_to_cart_page()
            assert cart_page.check_item_is_in_cart(item) == True

        else:
            assert False


    @pytest.mark.parametrize("items, first_name, last_name, zip_code",[
        (["Sauce Labs Backpack", "Sauce Labs Bike Light"],
         "TestUser",
         "TestUser",
         "123")
    ])
    def test_cart_total_calculation(self, driver_init, logged_in_app, items, first_name, last_name, zip_code):

        calculated_total = 0

        for item in items:
            calculated_total += logged_in_app.get_item_price(item)
            logged_in_app.add_item_to_cart(item)

        checkout_page = logged_in_app.navigate_to_cart_page().click_checkout_button()
        checkout_page.checkout(first_name, last_name, zip_code)

        for item in items:
            assert checkout_page.check_item_is_on_checkout(item) == True

        calculated_tax = round(calculated_total * 0.08, 2)

        assert checkout_page.get_item_subtotal() == calculated_total
        assert checkout_page.get_tax_rate() == calculated_tax
        assert checkout_page.get_total_sum() == calculated_total + calculated_tax


    @pytest.mark.parametrize("item,first_name, last_name, zip_code", [
        ("Sauce Labs Backpack", "test_user", "test_user", "123")
    ])
    def test_checkout_completion(self, driver_init, logged_in_app, item, first_name, last_name, zip_code):
        logged_in_app.add_item_to_cart(item)

        cart_page = logged_in_app.navigate_to_cart_page()

        checkout_page = cart_page.click_checkout_button()
        checkout_page.checkout(first_name, last_name, zip_code)
        checkout_page.click_finish_button()

        assert checkout_page.check_checkout_complete_message() == True

        cart_page = checkout_page.navigate_to_cart_page()

        assert cart_page.is_cart_empty() == True
