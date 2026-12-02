import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, start_guest_checkout, complete_billing_and_shipping

driver = create_driver()
wait = WebDriverWait(driver, 10)

try:
    print("----- TC-23 : Confirm order and generate order number -----")

    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)

    driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Payments.CashOnDelivery']"))
    ).click()
    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_method input.payment-method-next-step-button"
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#opc-payment_info input.payment-info-next-step-button"))
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#opc-confirm_order input.confirm-order-next-step-button"))
    ).click()

    wait.until(EC.url_contains("/checkout/completed"))
    assert "/checkout/completed" in driver.current_url

    completed_text = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".order-completed"))
    ).text
    assert "Your order has been successfully processed!" in completed_text
    order_match = re.search(r"Order number:\s*(\d+)", completed_text, re.IGNORECASE)
    assert order_match
    print(f"   PASSED (Order #{order_match.group(1)})")
finally:
    driver.quit()
