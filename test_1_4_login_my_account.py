"""
Test 1.4 (TC-04) | PASS | Log in and open My Account
Input / Action: Log in with valid credentials and click the account email link in the header.
Expected Result: Navigates to /customer/info and displays "My account".
"""

import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_1_4_login_my_account(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 10)
    email = f"youssef_{int(time.time() * 1000)}@example.com"
    password = "Gamil20/20"

    # Register a fresh user and log out
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register"))).click()
    driver.find_element(By.ID, "FirstName").send_keys("youssef")
    driver.find_element(By.ID, "LastName").send_keys("Alkashif")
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
    assert "/customer/info" in driver.current_url, f"Expected /customer/info, got {driver.current_url}"

    title = driver.find_element(By.CLASS_NAME, "page-title").text
    assert "My account" in title, f"Expected 'My account' in title, got '{title}'"

    driver.find_element(By.CLASS_NAME, "ico-logout").click()


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
