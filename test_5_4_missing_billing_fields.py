"""
Test 5.4 (TC-24) | NEG/FAIL | Submit Billing Address with missing required fields
Input / Action: Leave City and Zip / postal code blank on Billing step and click Continue.
Expected Behavior: Blocks step transition and highlights missing fields
                   ("City is required", "Zip / postal code is required").
Test Outcome: Intentionally FAILS in pytest because missing required fields block checkout.
"""

import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from conftest import start_guest_checkout


def test_5_4_missing_billing_fields(driver):
    start_guest_checkout(driver)

    # Fill required fields EXCEPT City and Zip / postal code
    driver.find_element(By.ID, "BillingNewAddress_FirstName").send_keys("Test")
    driver.find_element(By.ID, "BillingNewAddress_LastName").send_keys("User")
    driver.find_element(By.ID, "BillingNewAddress_Email").send_keys("testuser@example.com")
    Select(driver.find_element(By.ID, "BillingNewAddress_CountryId")).select_by_visible_text("United States")
    time.sleep(1)
    driver.find_element(By.ID, "BillingNewAddress_Address1").send_keys("123 Main St")
    driver.find_element(By.ID, "BillingNewAddress_PhoneNumber").send_keys("1234567890")

    # Ensure City and Zip / postal code are blank
    driver.find_element(By.ID, "BillingNewAddress_City").clear()
    driver.find_element(By.ID, "BillingNewAddress_ZipPostalCode").clear()

    # Click Continue on Billing Address
    driver.find_element(
        By.CSS_SELECTOR, "#opc-billing input.new-address-next-step-button"
    ).click()

    # Check for validation errors on the Billing step
    error_els = driver.find_elements(By.CSS_SELECTOR, "#opc-billing .field-validation-error")
    errors = [el.text.strip() for el in error_els if el.text.strip()]
    if errors:
        pytest.fail(
            f"TC-24 NEG/FAIL: Billing step blocked with validation errors: {errors}"
        )

    # Otherwise assert Shipping Address step became active
    shipping_btn = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#opc-shipping input.new-address-next-step-button")
        )
    )
    assert shipping_btn.is_displayed(), "TC-24 NEG/FAIL: Shipping step did not open"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
