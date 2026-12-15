"""Careers Page Object"""


from page_objects.base_page import BasePage
from locators.locators import Locators


class CareersPage(BasePage):
    def click_start_your_jobs_here_link(self):
        self.find(Locators.START_YOUR_SEARCH_HERE_LINK).click()
