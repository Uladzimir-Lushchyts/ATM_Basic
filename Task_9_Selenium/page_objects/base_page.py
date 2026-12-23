"""Base Page Object Class"""


from selenium.common import StaleElementReferenceException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from Task_9_Selenium.locators.locators import Locators


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver


    def open(self, url: str):
        self.driver.get(url)


    def find(self, locator: tuple[str, str]):
        return WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))


    def click(self,locator: tuple[str, str]):

        for _ in range(3):
            try:
                element = WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(locator))
                element.click()
                return
            except StaleElementReferenceException:
                continue
        raise StaleElementReferenceException(f"Element remained stale after 3 retries: {locator}")


    def type_text(self, locator: tuple[str, str], text: str):
        element = self.find(locator)
        element.send_keys(text)
        (WebDriverWait(self.driver, 10).until(
            expected_conditions.text_to_be_present_in_element_value(locator, text)
            )
        )


    def navigate_to_cart_page(self):
        from Task_9_Selenium.page_objects.cart_page import CartPage

        self.click(Locators.LANDING_CART_LINK)

        return CartPage(self.driver)
