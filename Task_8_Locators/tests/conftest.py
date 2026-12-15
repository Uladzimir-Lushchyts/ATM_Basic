"""Configuration file for tests"""


import pytest
from selenium import webdriver


@pytest.fixture(scope="session")
def driver_init():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(20)
    yield driver
    driver.quit()