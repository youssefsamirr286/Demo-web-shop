"""
Shared pytest configuration, WebDriver fixture, and checkout helpers.
Website: https://demowebshop.tricentis.com/
"""

import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "https://demowebshop.tricentis.com/"


@pytest.fixture(scope="session")
def driver():
    """Set up and tear down a single Chrome WebDriver session for all tests."""
    chrome_options = Options()
    # Uncomment the next line to run headless (no browser window)
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-gpu")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


def start_guest_checkout(driver):
    """Start a clean guest session, add a product to cart, and reach One Page Checkout."""
    driver.get(BASE_URL)
    driver.delete_all_cookies()

    # Add 14.1-inch Laptop to cart
    driver.get(BASE_URL + "141-inch-laptop")
    driver.find_element(By.ID, "add-to-cart-button-31").click()
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".cart-qty"), "(1)")
    )

    # Go to shopping cart, accept terms, and proceed as guest
    driver.get(BASE_URL + "cart")
    driver.find_element(By.ID, "termsofservice").click()
    driver.find_element(By.ID, "checkout").click()

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input.button-1.checkout-as-guest-button"))
    ).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "BillingNewAddress_FirstName"))
    )


def complete_billing_and_shipping(driver):
    """Fill required Billing Address fields and advance through Shipping to Payment Method."""
    driver.find_element(By.ID, "BillingNewAddress_FirstName").send_keys("Test")
    driver.find_element(By.ID, "BillingNewAddress_LastName").send_keys("User")
    driver.find_element(By.ID, "BillingNewAddress_Email").send_keys("testuser@example.com")
    Select(driver.find_element(By.ID, "BillingNewAddress_CountryId")).select_by_visible_text("United States")
    time.sleep(1)
    driver.find_element(By.ID, "BillingNewAddress_City").send_keys("New York")
    driver.find_element(By.ID, "BillingNewAddress_Address1").send_keys("123 Main St")
    driver.find_element(By.ID, "BillingNewAddress_ZipPostalCode").send_keys("10001")
    driver.find_element(By.ID, "BillingNewAddress_PhoneNumber").send_keys("1234567890")
    driver.find_element(By.CSS_SELECTOR, "#opc-billing input.new-address-next-step-button").click()

    # Shipping Address step
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#opc-shipping input.new-address-next-step-button"))
    ).click()

    # Wait for Shipping Method step
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"))
    )


def add_product_to_cart(driver, path):
    driver.get(f"{BASE_URL.rstrip('/')}/{path.lstrip('/')}")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input.add-to-cart-button"))
    ).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".bar-notification.success"))
    )


def go_to_cart(driver):
    driver.get(f"{BASE_URL.rstrip('/')}/cart")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "table.cart"))
    )
