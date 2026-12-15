"""Class with all the locators from https://www.epam.com/"""


from selenium.webdriver.common.by import By


class Locators:

    # Homepage locators
    CAREERS_LINK = (By.LINK_TEXT, "Careers")
    MAGNIFIER_ICON = (By.CLASS_NAME, "header-search__button")
    MAGNIFIER_SEARCH_INPUT = (By.ID, "new_form_search")
    MAGNIFIER_SEARCH_BUTTON = (By.CLASS_NAME, "custom-search-button")
    MAGNIFIER_SEARCH_RESULTS_LINKS = (By.CLASS_NAME, "search-results__title-link")

    # Career page locators
    START_YOUR_SEARCH_HERE_LINK = (By.XPATH, "//div[@class='pinned-button']//a[@class='button-body']")

    # Jobs page locators
    JOBS_SEARCH_INPUT = (By.NAME, "search")
    JOBS_COUNTRY_DROP_DOWN = (By.CSS_SELECTOR, "input[aria-label='Choose your country']")
    JOBS_COUNTRY_DROP_DOWN_ALL_OPTION = (By.XPATH, "//span[text()='All available countries']/ancestor::a")
    JOBS_COUNTRY_DROP_DOWN_KEYWORD_OPTION = "//span[text()='{}']/ancestor::a"
    JOBS_REMOTE_CHECKBOX = (By.CLASS_NAME,"Checkbox_label__DlX3A")
    JOBS_SEARCH_BUTTON = (By.XPATH, "//button[@type='submit' and @name='submit_search_box_button']")
    JOBS_LATEST_JOB_CARD_LINK = (By.CSS_SELECTOR, "div[data-testid='accordion-section-container'] svg")
    JOBS_CARD_DESCRIPTION = (By.CSS_SELECTOR, "div[data-testid='accordion-section-container'] div[data-testid='categories-container']")