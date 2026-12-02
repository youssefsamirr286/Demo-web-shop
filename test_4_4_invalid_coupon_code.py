import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, add_product_to_cart, go_to_cart

driver = create_driver()
wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-19 : Apply invalid discount coupon code -----")

    add_product_to_cart(driver, "health")
    go_to_cart(driver)

    driver.find_element(By.NAME, "discountcouponcode").send_keys("FAKECODE99")
    driver.find_element(By.NAME, "applydiscountcouponcode").click()

    msg = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".coupon-box .message"))
    ).text.strip()

    if "couldn" in msg and "applied" in msg:
        print(f"   FAILED - {msg}")
        exit_code = 1
    else:
        assert "applied" in msg.lower()
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
