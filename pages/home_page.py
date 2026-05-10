from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    PASSWORD_INPUT = (
        By.ID,
        "password"
    )

    ENTER_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Enter')]"
    )

    SEARCH_ICON = (
        By.CSS_SELECTOR,
        "summary.header__icon--search"
    )

    SEARCH_INPUT = (
        By.XPATH,
        "//input[@type='search']"
    )

    SEARCH_RESULTS = (
        By.ID,
        "product-grid"
    )

    PRODUCT_CARD = (
        By.XPATH,
        "//a[contains(@href,'snowboard-hydrogen')]"
    )

    ADD_TO_CART_BUTTON = (
        By.XPATH,
        "//button[@name='add']"
    )

    CART_BUBBLE = (
        By.CSS_SELECTOR,
        ".cart-count-bubble"
    )

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 60)

    def open_application(self, url):

        self.driver.get(url)

    def enter_store_password(self, password):

        password_input = self.wait.until(
            EC.visibility_of_element_located(
                self.PASSWORD_INPUT
            )
        )

        password_input.clear()

        password_input.send_keys(password)

        enter_button = self.wait.until(
            EC.presence_of_element_located(
                self.ENTER_BUTTON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            enter_button
        )

    def search_product(self, product_name):

        # Click Search Icon
        search_icon = self.wait.until(
            EC.element_to_be_clickable(
                self.SEARCH_ICON
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            search_icon
        )

        # Search Input
        search_box = self.wait.until(
            EC.visibility_of_element_located(
                self.SEARCH_INPUT
            )
        )

        search_box.clear()

        search_box.send_keys(product_name)

        search_box.send_keys(Keys.ENTER)

        # Wait for Search Results
        self.wait.until(
            EC.visibility_of_element_located(
                self.SEARCH_RESULTS
            )
        )

    def open_selected_product(self):

        # Wait for Product
        product = self.wait.until(
            EC.presence_of_element_located(
                self.PRODUCT_CARD
            )
        )

        # Scroll to Product
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            product
        )

        # Click Product
        self.driver.execute_script(
            "arguments[0].click();",
            product
        )

    def add_product_to_cart(self):

        # Wait for Add To Cart
        add_button = self.wait.until(
            EC.element_to_be_clickable(
                self.ADD_TO_CART_BUTTON
            )
        )

        # Scroll to Button
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            add_button
        )

        # Click Add To Cart
        self.driver.execute_script(
            "arguments[0].click();",
            add_button
        )

    def validate_cart_updated(self):

        cart = self.wait.until(
            EC.visibility_of_element_located(
                self.CART_BUBBLE
            )
        )

        return cart.is_displayed()