from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, start_guest_checkout, complete_billing_and_shipping

driver = create_driver()
wait = WebDriverWait(driver, 10)

try:
    print("----- TC-22 : Select Cash On Delivery (COD) payment -----")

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

    payment_info_box = wait.until(
        EC.visibility_of_element_located((By.ID, "checkout-payment-info-load"))
    )
    assert "COD" in payment_info_box.text

    driver.find_element(
        By.CSS_SELECTOR, "#opc-payment_info input.payment-info-next-step-button"
    ).click()

    confirm_btn = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#opc-confirm_order input.confirm-order-next-step-button")
        )
    )
    assert confirm_btn.is_displayed()

    confirm_text = driver.find_element(By.ID, "checkout-confirm-order-load").text
    assert "Cash On Delivery (COD)" in confirm_text or "Payment method additional fee" in confirm_text
    print("   PASSED ")
finally:
    driver.quit()
