from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, start_guest_checkout, complete_billing_and_shipping

driver = create_driver()
wait = WebDriverWait(driver, 10)

try:
    print("----- TC-21 : Complete Billing & Shipping Address steps -----")

    start_guest_checkout(driver)
    complete_billing_and_shipping(driver)

    shipping_method_btn = driver.find_element(
        By.CSS_SELECTOR, "#opc-shipping_method input.shipping-method-next-step-button"
    )
    assert shipping_method_btn.is_displayed()
    shipping_method_btn.click()

    payment_method_btn = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#opc-payment_method input.payment-method-next-step-button")
        )
    )
    assert payment_method_btn.is_displayed()
    print("   PASSED ")
finally:
    driver.quit()
