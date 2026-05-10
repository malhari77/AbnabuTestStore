from pages.home_page import HomePage
from utils.driver_factory import get_driver


BASE_URL = "https://adnabu-store-assignment1.myshopify.com/"

STORE_PASSWORD = "adnabuQA"

PRODUCT_NAME = "The Multi-managed Snowboard"


def test_search_and_add_to_cart():

    driver = get_driver()

    try:

        home_page = HomePage(driver)

        # Open Application
        home_page.open_application(BASE_URL)

        # Enter Store Password
        home_page.enter_store_password(STORE_PASSWORD)

        # Search Product
        home_page.search_product(PRODUCT_NAME)

        # Open Product
        home_page.open_selected_product()

        # Add To Cart
        home_page.add_product_to_cart()

        # Validate Cart
        assert home_page.validate_cart_updated()

        print("Test Passed Successfully")

    finally:

        driver.quit()