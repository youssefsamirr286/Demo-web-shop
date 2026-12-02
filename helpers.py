"""
Shared helpers for Demo Web Shop Selenium scripts (plain Selenium, no pytest).
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://demowebshop.tricentis.com/"


def create_driver():
    """Launch Firefox WebDriver, maximize window, and set implicit wait."""
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(10)
    return driver


def start_guest_checkout(driver):
    """Add 14.1-inch Laptop to cart, accept terms, and reach One Page Checkout as guest."""
    driver.get(BASE_URL + "141-inch-laptop")
    driver.find_element(By.ID, "add-to-cart-button-31").click()
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".cart-qty"), "(1)")
    )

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
    """Fill required Billing Address fields and advance through Shipping to Shipping Method."""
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

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#opc-shipping input.new-address-next-step-button"))
    ).click()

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
