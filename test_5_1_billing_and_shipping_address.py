"""
Test 5.1 (TC-21) | PASS | Complete Billing & Shipping Address steps
Input / Action: Fill required fields (Country, City, Address 1, Zip, Phone) and click Continue.
Expected Result: Advances smoothly to Shipping Method and Payment Method steps.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import start_guest_checkout, complete_billing_and_shipping


def test_5_1_billing_and_shipping_address(driver):
    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)

    # Verify Shipping Method step is active/visible, then continue to Payment Method
    shipping_method_btn = driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"
    )
    assert shipping_method_btn.is_displayed(), "Shipping Method step did not become visible"
    shipping_method_btn.click()

    # Verify Payment Method step is reached
    payment_method_btn = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#opc-payment_method input.payment-method-next-step-button")
        )
    )
    assert payment_method_btn.is_displayed(), "Payment Method step did not become visible"

    print("✅ Test 5.1 (TC-21) PASSED — Advanced smoothly to Shipping Method and Payment Method")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
