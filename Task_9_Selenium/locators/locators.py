"""Class with all the locators from https://www.saucedemo.com/"""


from selenium.webdriver.common.by import By


class Locators:
    # Login page locators
    LOGIN_USERNAME_FIELD = (By.ID, "user-name")
    LOGIN_PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID,"login-button")
    LOGIN_ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")


    #Landing page locators
    LANDING_LOGO = (By.CLASS_NAME, "app_logo")
    LANDING_CONTAINER_FOR_ITEMS = (By.CLASS_NAME, "inventory_container")
    LANDING_ITEM_CARD = ("//div[@data-test='inventory-item-description']"
                         "[.//div[@data-test='inventory-item-name' and text() = '{}']]")
    LANDING_ADD_TO_CART_BUTTON = (By.XPATH, ".//button[text()='Add to cart']")
    LANDING_REMOVE_BUTTON = (By.XPATH, ".//button[text()='Remove']")
    LANDING_ITEM_PRICE = (By.XPATH, ".//div[@data-test='inventory-item-price']")
    LANDING_CART_LINK = (By.CLASS_NAME,"shopping_cart_link")


    # Cart page locators
    CART_ITEM_LIST = (By.CLASS_NAME, "cart-list")
    CART_ITEM_CARD = ("//div[@data-test='inventory-item']"
                 "[.//div[@data-test='inventory-item-name' and text() = '{}']]")
    CART_ITEM_ALL_CARDS = (By.XPATH, "//div[@data-test='inventory-item'][.//div[@data-test='inventory-item-name']]")
    CART_ITEM_PRICE = (By.XPATH, ".//div[@data-test='inventory-item-price']")
    CART_CHECKOUT_BUTTON = (By.CLASS_NAME,"checkout_button")


    #Checkout page
    CHECKOUT_FIRST_NAME_INPUT = (By.ID, "first-name")
    CHECKOUT_LAST_NAME_INPUT = (By.ID, "last-name")
    CHECKOUT_ZIP_INPUT = (By.ID, "postal-code")
    CHECKOUT_CONTINUE_BUTTON = (By.ID,"continue")
    CHECKOUT_ITEMS_SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    CHECKOUT_TAX = (By.CLASS_NAME, "summary_tax_label")
    CHECKOUT_TOTAL = (By.CLASS_NAME, "summary_total_label")
    CHECKOUT_ITEM_CARD = ("//div[@data-test='inventory-item']"
                      "[.//div[@data-test='inventory-item-name' and text() = '{}']]")
    CHECKOUT_ITEM_ALL_CARDS = (By.XPATH, "//div[@data-test='inventory-item'][.//div[@data-test='inventory-item-name']]")
    CHECKOUT_FINISH_BUTTON = (By.ID, "finish")
    CHECKOUT_COMPLETE_CONTAINER = (By.ID,"checkout_complete_container")