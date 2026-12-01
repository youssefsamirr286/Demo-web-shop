"""
Test 5.3 (TC-23) | PASS | Confirm order and generate order number
Input / Action: Click Confirm on final review step.
Expected Result: Redirects to /checkout/completed/ with
                 "Your order has been successfully processed!" and unique Order Number.
"""

import re
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import start_guest_checkout, complete_billing_and_shipping


def test_5_3_confirm_order(driver):
    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)
    wait = WebDriverWait(driver, 10)

    # Advance past Shipping Method
    driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"
    ).click()

    # Select Cash On Delivery (COD) and continue
    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Payments.CashOnDelivery']"))
    ).click()
    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_method input.payment-method-next-step-button"
    ).click()

    # Confirm Payment Information
    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#opc-payment_info input.payment-info-next-step-button"))
    ).click()

    # Click Confirm on final review step
    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#opc-confirm_order input.confirm-order-next-step-button"))
    ).click()

    # Verify redirect to /checkout/completed/
    wait.until(EC.url_contains("/checkout/completed"))
    assert "/checkout/completed" in driver.current_url, (
        f"Expected /checkout/completed/, got {driver.current_url}"
    )

    # Verify success message and unique Order Number
    completed_section = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".order-completed"))
    )
    completed_text = completed_section.text
    assert "Your order has been successfully processed!" in completed_text, (
        f"Success message not found in: '{completed_text}'"
    )
    order_match = re.search(r"Order number:\s*(\d+)", completed_text, re.IGNORECASE)
    assert order_match, f"Order number not found in: '{completed_text}'"

    print(f"✅ Test 5.3 (TC-23) PASSED — Order #{order_match.group(1)} confirmed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
