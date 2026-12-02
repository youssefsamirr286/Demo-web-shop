import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, start_guest_checkout, complete_billing_and_shipping

driver = create_driver()
wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-25 : Submit Credit Card payment with invalid card details -----")

    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)

    driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Payments.Manual']"))
    ).click()
    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_method input.payment-method-next-step-button"
    ).click()

    wait.until(EC.visibility_of_element_located((By.ID, "CardNumber")))

    driver.find_element(By.ID, "CardholderName").send_keys("Test User")
    driver.find_element(By.ID, "CardNumber").send_keys("1234567890")
    Select(driver.find_element(By.ID, "ExpireMonth")).select_by_value("1")
    Select(driver.find_element(By.ID, "ExpireYear")).select_by_index(0)
    driver.find_element(By.ID, "CardCode").send_keys("123")

    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_info input.payment-info-next-step-button"
    ).click()

    error_boxes = driver.find_elements(
        By.CSS_SELECTOR, "#opc-payment_info .validation-summary-errors"
    )
    if error_boxes and error_boxes[0].text.strip():
        print(f"   FAILED - {error_boxes[0].text.strip()}")
        exit_code = 1
    else:
        confirm_btn = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "#opc-confirm_order input.confirm-order-next-step-button")
            )
        )
        assert confirm_btn.is_displayed()
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
