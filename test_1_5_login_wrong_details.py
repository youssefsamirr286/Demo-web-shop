import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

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

    print(" ----- TC_05: Log in with wrong details ----- ")
    print("     ##@ wrong password ##@")
    wrong_password = "wrongBruno69"
    login_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login")))
    login_link.click()
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys(wrong_password)
    driver.find_element(By.CLASS_NAME, "login-button").click()
    error = driver.find_element(By.CLASS_NAME, "validation-summary-errors").text
    try:
        assert "Login was successful" in error  # TC_04 fails
        print("   PASSED")
    except AssertionError:
        print("   FAILED - expected 'Login was successful' but the page showed:")
        print("   " + error)
        exit_code = 1

    print("      ##@ unregistered email ##@")
    login_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login")))
    login_link.click()
    driver.find_element(By.ID, "Email").send_keys("nobody_" + email)
    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.CLASS_NAME, "login-button").click()

    error = driver.find_element(By.CLASS_NAME, "validation-summary-errors").text
    try:
        assert "Login was successful" in error
        print("   PASSED")
    except AssertionError:
        print("   FAILED - expected 'Login was successful' but the page showed:")
        print("   " + error)
        exit_code = 1
finally:
    driver.quit()

sys.exit(exit_code)
