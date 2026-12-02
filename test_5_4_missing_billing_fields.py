import sys
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, start_guest_checkout

driver = create_driver()
wait = WebDriverWait(driver, 5)
exit_code = 0

try:
    print("----- TC-24 : Submit Billing Address with missing required fields -----")

    start_guest_checkout(driver)

    driver.find_element(By.ID, "BillingNewAddress_FirstName").send_keys("Test")
    driver.find_element(By.ID, "BillingNewAddress_LastName").send_keys("User")
    driver.find_element(By.ID, "BillingNewAddress_Email").send_keys("testuser@example.com")
    Select(driver.find_element(By.ID, "BillingNewAddress_CountryId")).select_by_visible_text("United States")
    time.sleep(1)
    driver.find_element(By.ID, "BillingNewAddress_Address1").send_keys("123 Main St")
    driver.find_element(By.ID, "BillingNewAddress_PhoneNumber").send_keys("1234567890")

    driver.find_element(By.ID, "BillingNewAddress_City").clear()
    driver.find_element(By.ID, "BillingNewAddress_ZipPostalCode").clear()

    driver.find_element(
        By.CSS_SELECTOR, "#opc-billing input.new-address-next-step-button"
    ).click()

    error_els = driver.find_elements(By.CSS_SELECTOR, "#opc-billing .field-validation-error")
    errors = [el.text.strip() for el in error_els if el.text.strip()]
    if errors:
        print(f"   FAILED - {errors}")
        exit_code = 1
    else:
        shipping_btn = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "#opc-shipping input.new-address-next-step-button")
            )
        )
        assert shipping_btn.is_displayed()
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
