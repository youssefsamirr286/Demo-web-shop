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
    print("----- TC-03 : Register with mismatched passwords -----")

    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register"))).click()

    email = f"mismatch_{int(time.time())}@example.com"
    driver.find_element(By.ID, "FirstName").send_keys("youssef")
    driver.find_element(By.ID, "LastName").send_keys("Alkashif")
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys("Gamil20/20")
    driver.find_element(By.ID, "ConfirmPassword").send_keys("Different@999")
    driver.find_element(By.ID, "register-button").click()

    errors = driver.find_elements(By.CSS_SELECTOR, "[data-valmsg-for='ConfirmPassword']")
    if errors and errors[0].text.strip():
        print(f"   FAILED - {errors[0].text.strip()}")
        exit_code = 1
    else:
        message = driver.find_element(By.CLASS_NAME, "result").text
        assert "Your registration completed" in message
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
