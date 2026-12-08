"""
Tests for the e_commerce application
"""

import pytest


class TestUserRegistration:
    """Tests for user registration"""

    def test_user_registration(self, app):
        """Tests user registration."""
        assert app.register_user("user_1", "12345") is True

    def test_duplicate_user(self, app):
        """Tests user duplication registration."""
        # Register first so the test doesn't depend on test_user_registration
        app.register_user("duplicate_user", "12345")
        assert app.register_user("duplicate_user", "12345") is False

    @pytest.mark.xfail(reason="Password validation is not yet implemented")
    def test_user_registration_empty_pass(self, app):
        """Negative test: User registration with empty password"""
        assert not app.register_user("User_No_password", "")


class TestListProducts:  # pylint: disable=too-few-public-methods
    """Tests for the product listing"""

    @pytest.mark.parametrize(
        "item, expected_price",
        [
            ("apple", 1.0),
            ("banana", 0.5),
            ("orange", 0.75)

        ]
    )
    def test_list_products(self, registered_app, item, expected_price):
        """Checks the product list and price is correct"""
        assert registered_app.list_products()[item] == expected_price


class TestCartAndCheckout:
    """Tests for the shopping cart and checkout"""

    @pytest.fixture(autouse=True)
    def app_clear_cart(self, registered_app):
        """Clears the cart before each test, so tests don't share state"""
        registered_app.cart.clear()


    @pytest.mark.parametrize(
        "username, product, quantity, is_added",
        [
            # Exiting user, existing product -> added
            ("test_user", "apple", 5, True),
            # Not existing user, existing product -> not added
            ("not_existing_user", "banana", 2, False),
            # Existing user, not existing product -> not added
            ("test_user", "mandarin", 1, False),
            # Zero product quantity
            ("test_user", "apple", 0, True),
            # Negative product quantity
            ("test_user", "apple", -5, True),
        ]
    )
    def test_add_to_cart(self, registered_app, username, product, quantity, is_added):
        """
        Adds products to the cart
        Checks if product is added to the cart
        Checks if the quantity is correctly added
        """
        result = registered_app.add_to_cart(username, product, quantity)

        assert result == is_added, \
            f"The product has not been added to the cart: {username}, {product}, {quantity}"

        if result:
            assert registered_app.cart[product] == quantity, \
                (f"The quantity for the {product} is incorrect: "
                 f"expected {quantity}, got {registered_app.cart[product]}")


    def test_cart_update_quantity(self, registered_app):
        """Adds the same product to the cart and checks if the quantity is updated"""

        registered_app.add_to_cart("test_user", "apple", 1)
        registered_app.add_to_cart("test_user", "apple", 2)

        assert registered_app.cart["apple"] == 3

    def test_checkout(self, registered_app):
        """Adds some products to the cart and checks if checkout is successful"""
        registered_app.add_to_cart("test_user", "apple", 5)
        registered_app.add_to_cart("test_user", "banana", 2)
        registered_app.add_to_cart("test_user", "orange", 1)

        assert registered_app.checkout() == 6.75
        assert registered_app.cart == {}

    def test_checkout_empty(self, registered_app):
        """Negative test: Empty cart checkout is handled correctly"""
        assert registered_app.checkout() == 0

    @pytest.mark.skip("App method is not implemented yet")
    def test_remove_from_cart(self):
        """Not implemented yet. The method will test cart remove function"""
