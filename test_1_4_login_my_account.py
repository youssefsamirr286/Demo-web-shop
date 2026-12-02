from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    first_name = "youssef"
    last_name = "Alkashif"
    password = "Gamil20/20"
    email = f"youssef_{int(time.time())}@example.com"

    print("----- TC-04 : Log in and open My Account -----")

    # Register a fresh user and log out
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register"))).click()
    driver.find_element(By.ID, "FirstName").send_keys(first_name)
    driver.find_element(By.ID, "LastName").send_keys(last_name)
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.ID, "ConfirmPassword").send_keys(password)
    driver.find_element(By.ID, "register-button").click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "result")))
    driver.find_element(By.CLASS_NAME, "ico-logout").click()

    # Log in with the created user
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login"))).click()
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.CLASS_NAME, "login-button").click()

    # Open My Account from header
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".header-links .account"))).click()
    assert "/customer/info" in driver.current_url

    title = driver.find_element(By.CLASS_NAME, "page-title").text
    assert "My account" in title
    print("   PASSED ")

    driver.find_element(By.CLASS_NAME, "ico-logout").click()
finally:
    driver.quit()
