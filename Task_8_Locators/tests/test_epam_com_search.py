"""Tests for epam.com navigation and search."""

import pytest


from page_objects.careers_page import CareersPage
from page_objects.home_page import HomePage
from page_objects.jobs_page import (JobsPage)


class TestJobSearch:

    @pytest.mark.parametrize(
        "country, search_input",
        [
            ("Belarus", "Python")
        ]
    )
    def test_job_search_by_keyword(self, driver_init, country, search_input):
        home_page = HomePage(driver_init)
        careers_page = CareersPage(driver_init)
        jobs_page = JobsPage(driver_init)

        home_page.open_home_page()
        home_page.click_on_careers_link()
        careers_page.click_start_your_jobs_here_link()
        jobs_page.select_remote_option()
        jobs_page.set_custom_location(country)
        jobs_page.type_job_search_field(search_input)
        jobs_page.click_search_button()
        jobs_page.expand_latest_job_card()

        assert jobs_page.is_keyword_present_in_job_card(search_input) == True


class TestMagnifierSearch:

    @pytest.mark.parametrize(
        "search_input",
        [
            "BLOCKCHAIN",
            "Cloud",
            "Automation"
        ]
    )
    def test_magnifier_search_by_keyword(self, driver_init, search_input):
        home_page = HomePage(driver_init)

        home_page.open_home_page()
        home_page.click_on_magnifier_icon()
        home_page.type_search_input(search_input)
        home_page.click_search_button()

        assert home_page.check_search_results_contain_keyword(search_input) == True
