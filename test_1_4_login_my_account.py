import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    first_name = 'youssef'
    Last_name = 'Alkashif'
    password = 'Gamil20/20'
    email = f"youssef_{int(time.time())}@example.com"

    # Register user first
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

    print("----- TC-04 : Valid user login -----")

    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login"))).click()
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.CLASS_NAME, "login-button").click()

    assert driver.current_url.rstrip("/") == "https://demowebshop.tricentis.com"
    header_email = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".header-links .account"))
    ).text
    assert header_email == email
    print("   PASSED ")

    driver.find_element(By.CLASS_NAME, "ico-logout").click()
finally:
    driver.quit()
