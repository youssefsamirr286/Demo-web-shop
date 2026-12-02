import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/141-inch-laptop")
driver.maximize_window()
driver.implicitly_wait(10)

wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-15 : Add 14.1-inch Laptop with invalid quantity (0) -----")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

    qty = driver.find_element(By.CSS_SELECTOR, "input.qty-input")
    qty.clear()
    qty.send_keys("0")
    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    bar = wait.until(EC.visibility_of_element_located((By.ID, "bar-notification")))
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text

    if "error" in (bar.get_attribute("class") or "") or "Quantity should be positive" in message:
        print(f"   FAILED - {message}")
        exit_code = 1
    else:
        after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))
        assert after > before
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
