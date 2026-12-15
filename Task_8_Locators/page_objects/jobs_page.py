"""Jobs Page Object"""


from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


from page_objects.base_page import BasePage
from locators.locators import Locators


class JobsPage(BasePage):
    def type_job_search_field(self, text):
        self.click(Locators.JOBS_SEARCH_INPUT)
        self.type_text(Locators.JOBS_SEARCH_INPUT, text)


    def set_custom_location(self, location: str):
        self.type_text(Locators.JOBS_COUNTRY_DROP_DOWN, location)
        locator = Locators.JOBS_COUNTRY_DROP_DOWN_KEYWORD_OPTION.format(location)
        css_locator = (By.XPATH, locator)
        self.click(css_locator)


    def select_remote_option(self):
        self.click(Locators.JOBS_REMOTE_CHECKBOX)


    def click_search_button(self):
        old_search_results = self.find(Locators.JOBS_LATEST_JOB_CARD_LINK)
        self.click(Locators.JOBS_SEARCH_BUTTON)
        WebDriverWait(self.driver, 10).until(expected_conditions.staleness_of(old_search_results))


    def expand_latest_job_card(self):
        self.click(Locators.JOBS_LATEST_JOB_CARD_LINK)


    def get_section_text(self) -> str:
        job_description = self.find(Locators.JOBS_CARD_DESCRIPTION)
        return job_description.text


    def is_keyword_present_in_job_card(self, keyword: str) -> bool:
        text = self.get_section_text()
        return keyword.lower() in text.lower()
