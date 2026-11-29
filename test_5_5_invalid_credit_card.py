"""
Test 5.5 (TC-25) | NEG/FAIL | Submit Credit Card payment with invalid card details
Input / Action: Select Credit Card, enter invalid card number/expired date, and click Continue.
Expected Behavior: Rejects payment info with validation errors ("Wrong card number", "Card is expired").
Test Outcome: Intentionally FAILS in pytest because payment info is rejected.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from conftest import start_guest_checkout, complete_billing_and_shipping


def test_5_5_invalid_credit_card_details(driver):
    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)

    # Advance past Shipping Method
    driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"
    ).click()

    # Select Credit Card (Payments.Manual) and click Continue
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Payments.Manual']"))
    ).click()
    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_method input.payment-method-next-step-button"
    ).click()

    # Wait for Credit Card form
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "CardNumber"))
    )

    # Enter invalid card number and earliest expiration date
    driver.find_element(By.ID, "CardholderName").send_keys("Test User")
    driver.find_element(By.ID, "CardNumber").send_keys("1234567890")
    Select(driver.find_element(By.ID, "ExpireMonth")).select_by_value("1")
    Select(driver.find_element(By.ID, "ExpireYear")).select_by_index(0)
    driver.find_element(By.ID, "CardCode").send_keys("123")

    # Click Continue on Payment Information
    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_info input.payment-info-next-step-button"
    ).click()

    # Wait briefly for validation error or Confirm Order step
    error_boxes = driver.find_elements(
        By.CSS_SELECTOR, "#opc-payment_info .validation-summary-errors"
    )
    if error_boxes and error_boxes[0].text.strip():
        pytest.fail(
            f"TC-25 NEG/FAIL: Payment info rejected with validation error: '{error_boxes[0].text.strip()}'"
        )

    # Otherwise assert Confirm Order step unlocked
    confirm_btn = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#opc-confirm_order input.confirm-order-next-step-button")
        )
    )
    assert confirm_btn.is_displayed(), "TC-25 NEG/FAIL: Confirm Order step did not unlock"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
