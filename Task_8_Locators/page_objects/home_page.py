"""Home Page Object: https://www.epam.com/"""


from page_objects.base_page import BasePage
from locators.locators import Locators


class HomePage(BasePage):


    def open_home_page(self):
        self.open("https://www.epam.com/")


    def click_on_careers_link(self):
        return self.find(Locators.CAREERS_LINK).click()


    def click_on_magnifier_icon(self):
        return self.find(Locators.MAGNIFIER_ICON).click()


    def type_search_input(self, text: str):
        self.click(Locators.MAGNIFIER_SEARCH_INPUT)
        self.type_text(Locators.MAGNIFIER_SEARCH_INPUT, text)


    def click_search_button(self):
        return self.click(Locators.MAGNIFIER_SEARCH_BUTTON)


    def get_all_search_results(self):
        return self.driver.find_elements(*Locators.MAGNIFIER_SEARCH_RESULTS_LINKS)


    def check_search_results_contain_keyword(self, keyword: str):
        results = self.get_all_search_results()

        for a in results:
            if keyword not in a.text:
                return False
        return True
