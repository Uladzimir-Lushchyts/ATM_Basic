from selenium.webdriver.common.by import By

from Task_9_Selenium.locators.locators import Locators
from Task_9_Selenium.page_objects.base_page import BasePage
from Task_9_Selenium.page_objects.checkout_page import CheckoutPage


class CartPage(BasePage):
    def user_is_on_cart_page(self) -> bool:
        return bool(self.find(Locators.CART_ITEM_LIST))


    def get_item_price(self):
        return self.find(Locators.CART_ITEM_PRICE).text


    def check_item_is_in_cart(self, item_name: str) -> bool:
        locator_raw = Locators.CART_ITEM_CARD.format(item_name)
        item_locator = (By.XPATH, locator_raw)
        return bool(self.find(item_locator))


    def click_checkout_button(self):
        self.find(Locators.CART_CHECKOUT_BUTTON).click()
        return CheckoutPage(self.driver)


    def get_sum_of_all_cart_items(self):
        items = self.driver.find_elements(*Locators.CART_ITEM_ALL_CARDS)
        price_total = 0

        for item in items:
            raw_price = item.find_element(*Locators.CART_ITEM_PRICE).text.replace('$', "")
            price_total += float(raw_price)

        return price_total


    def is_cart_empty(self) -> bool:
        items = self.driver.find_elements(*Locators.CART_ITEM_ALL_CARDS)

        if len(items) == 0:
            return True
        else:
            return False
