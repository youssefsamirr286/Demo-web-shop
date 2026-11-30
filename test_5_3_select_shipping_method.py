"""
Test 5.3 (TC-23) | PASS | Select Shipping Method
"""
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import start_guest_checkout, complete_billing_and_shipping


def test_5_3_select_shipping_method(driver):
    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)
    wait = WebDriverWait(driver, 10)

    next_day_radio = driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input[value^='Next Day Air']"
    )
    next_day_radio.click()
    driver.find_element(
        By.CSS_SELECTOR,
        "#opc-shipping_method input.shipping-method-next-step-button",
    ).click()

    payment_btn = wait.until(
        EC.visibility_of_element_located(
            (
                By.CSS_SELECTOR,
                "#opc-payment_method input.payment-method-next-step-button",
            )
        )
    )
    assert payment_btn.is_displayed(), "TC-23: Payment Method step did not open"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
