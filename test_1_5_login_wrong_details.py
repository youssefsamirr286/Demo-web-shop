from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import sys
import time

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-05 : Log in with wrong details -----")

    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login"))).click()
    driver.find_element(By.ID, "Email").send_keys(f"nobody_{int(time.time())}@example.com")
    driver.find_element(By.ID, "Password").send_keys("wrongBruno69")
    driver.find_element(By.CLASS_NAME, "login-button").click()

    errors = driver.find_elements(By.CLASS_NAME, "validation-summary-errors")
    if errors and errors[0].text.strip():
        print(f"   FAILED - {errors[0].text.strip()}")
        exit_code = 1
    else:
        assert len(driver.find_elements(By.CSS_SELECTOR, ".header-links .account")) > 0
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
