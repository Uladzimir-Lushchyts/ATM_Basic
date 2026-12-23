"""Landing Page Object"""


from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from Task_9_Selenium.locators.locators import Locators
from Task_9_Selenium.page_objects.base_page import BasePage


class LandingPage(BasePage):
    def user_is_on_landing_page(self) -> bool:
        return bool(self.find(Locators.LANDING_LOGO) and self.find(Locators.LANDING_CONTAINER_FOR_ITEMS))


    def find_item_by_name(self, item_name: str) -> WebElement:
        locator_raw = Locators.LANDING_ITEM_CARD.format(item_name)
        item_card_locator = (By.XPATH, locator_raw)
        return self.find(item_card_locator)


    def add_item_to_cart(self, item_name: str) -> bool:
        item_card = self.find_item_by_name(item_name)

        if item_card:
            item_card.find_element(*Locators.LANDING_ADD_TO_CART_BUTTON).click()
            return True
        else:
            return False


    def check_item_has_remove_button(self, item_name: str) -> bool:
        item_card = self.find_item_by_name(item_name)

        if item_card:
            return bool(item_card.find_element(*Locators.LANDING_REMOVE_BUTTON))
        else:
            return False


    def get_item_price(self, item_name: str) -> float | None:
        item_card = self.find_item_by_name(item_name)

        if item_card:
            return float(item_card.find_element(*Locators.LANDING_ITEM_PRICE).text.replace("$", ""))
        else:
            return None
