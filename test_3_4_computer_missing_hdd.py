import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/build-your-own-computer")
driver.maximize_window()
driver.implicitly_wait(10)

wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-14 : Add 'Build your own computer' without choosing HDD -----")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))
    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    bar = wait.until(EC.visibility_of_element_located((By.ID, "bar-notification")))
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text

    if "error" in (bar.get_attribute("class") or ""):
        print(f"   FAILED - {message}")
        exit_code = 1
    else:
        after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))
        assert after == before + 1
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
