import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, add_product_to_cart, go_to_cart

driver = create_driver()
wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-20 : Checkout without accepting Terms of Service -----")

    add_product_to_cart(driver, "health")
    go_to_cart(driver)

    driver.find_element(By.ID, "checkout").click()

    modal = wait.until(
        EC.visibility_of_element_located((By.ID, "terms-of-service-warning-box"))
    )
    text = modal.text.strip()
    if text:
        print(f"   FAILED - {text}")
        exit_code = 1
    else:
        assert "/login" in driver.current_url or "/onepagecheckout" in driver.current_url
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
