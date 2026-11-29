"""
Test 5.2 (TC-22) | PASS | Select Cash On Delivery (COD) payment
Input / Action: Choose Cash On Delivery (COD), click Continue, and confirm Payment Information.
Expected Result: Displays COD payment fee summary and unlocks Confirm Order step.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import start_guest_checkout, complete_billing_and_shipping


def test_5_2_cash_on_delivery_payment(driver):
    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)

    # Advance past Shipping Method
    driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"
    ).click()

    # Wait for Payment Method step and choose Cash On Delivery (COD)
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Payments.CashOnDelivery']"))
    ).click()
    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_method input.payment-method-next-step-button"
    ).click()

    # Verify COD payment info message
    payment_info_box = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "checkout-payment-info-load"))
    )
    assert "COD" in payment_info_box.text, (
        f"Expected COD summary in payment info, got: '{payment_info_box.text}'"
    )

    # Confirm Payment Information
    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_info input.payment-info-next-step-button"
    ).click()

    # Verify Confirm Order step is unlocked and shows COD payment fee summary
    confirm_btn = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#opc-confirm_order input.confirm-order-next-step-button")
        )
    )
    assert confirm_btn.is_displayed(), "Confirm Order step was not unlocked"

    confirm_text = driver.find_element(By.ID, "checkout-confirm-order-load").text
    assert "Cash On Delivery (COD)" in confirm_text or "Payment method additional fee" in confirm_text, (
        f"Expected COD fee/summary in Confirm Order step, got: '{confirm_text}'"
    )

    print("✅ Test 5.2 (TC-22) PASSED — COD payment fee summary displayed and Confirm Order unlocked")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
