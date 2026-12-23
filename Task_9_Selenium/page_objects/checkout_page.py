"""Checkout Page Object"""
from selenium.webdriver.common.by import By

from Task_9_Selenium.locators.locators import Locators
from Task_9_Selenium.page_objects.base_page import BasePage


class CheckoutPage(BasePage):
    def enter_first_name(self, first_name: str):
        self.type_text(Locators.CHECKOUT_FIRST_NAME_INPUT, first_name)


    def enter_last_name(self, last_name: str):
        self.type_text(Locators.CHECKOUT_LAST_NAME_INPUT, last_name)


    def enter_zip_code(self, zip_code: str):
        self.type_text(Locators.CHECKOUT_ZIP_INPUT, zip_code)


    def click_continue_button(self):
        self.find(Locators.CHECKOUT_CONTINUE_BUTTON).click()


    def checkout(self, first_name: str, last_name: str, zip_code: str):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_zip_code(zip_code)
        self.click_continue_button()


    def get_item_subtotal(self) -> float:
        raw_subtotal = self.find(Locators.CHECKOUT_ITEMS_SUBTOTAL).text

        if raw_subtotal:
            return float(raw_subtotal.replace("Item total: $", ""))
        else:
            return 0


    def get_tax_rate(self) -> float:
        raw_tax = self.find(Locators.CHECKOUT_TAX).text

        if raw_tax:
            return float(raw_tax.replace("Tax: $", ""))
        else:
            return 0


    def get_total_sum(self) -> float | None:
        raw_total = self.find(Locators.CHECKOUT_TOTAL).text.replace("$", "").replace("Total: ", "")

        if raw_total:
            return float(raw_total)
        else:
            return None


    def check_item_is_on_checkout(self, item_name: str) -> bool:
        locator_raw = Locators.CHECKOUT_ITEM_CARD.format(item_name)
        item_locator = (By.XPATH, locator_raw)
        return bool(self.find(item_locator))


    def click_finish_button(self):
        self.find(Locators.CHECKOUT_FINISH_BUTTON).click()


    def check_checkout_complete_message(self) -> bool:
        return bool(self.find(Locators.CHECKOUT_COMPLETE_CONTAINER))
