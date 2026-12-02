import sys
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    first_name = 'youssef'
    Last_name = 'Alkashif'
    password = 'Gamil20/20'
    email = f"youssef_{int(time.time())}@example.com"

    # Register user first so the email already exists
    register_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register")))
    register_link.click()
    driver.find_element(By.ID, "FirstName").send_keys(first_name)
    driver.find_element(By.ID, "LastName").send_keys(Last_name)
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.ID, "ConfirmPassword").send_keys(password)
    driver.find_element(By.ID, "register-button").click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "result")))
    driver.find_element(By.CLASS_NAME, "ico-logout").click()

    print("----- TC-02 : Registration with already-registered email -----")

    register_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register")))
    register_link.click()

    driver.find_element(By.ID, "FirstName").send_keys(first_name)
    driver.find_element(By.ID, "LastName").send_keys(Last_name)
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.ID, "ConfirmPassword").send_keys(password)
    driver.find_element(By.ID, "register-button").click()

    errors = driver.find_elements(By.CLASS_NAME, "validation-summary-errors")
    if errors and "The specified email already exists" in errors[0].text:
        print(f"   FAILED - {errors[0].text.strip()}")
        exit_code = 1
    else:
        message = driver.find_element(By.CLASS_NAME, "result").text
        assert "Your registration completed" in message
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
