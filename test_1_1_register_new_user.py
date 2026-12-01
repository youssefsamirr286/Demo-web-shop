"""
Test 1.1 (TC-01) | PASS | Register a new user
Input / Action: Open Register page, fill valid user details with a unique email, and click Register.
Expected Result: Registration completes, user is logged in, and header displays the registered email.
"""

import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_1_1_register_new_user(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register"))).click()

    email = f"youssef_{int(time.time() * 1000)}@example.com"
    driver.find_element(By.ID, "gender-male").click()
    driver.find_element(By.ID, "FirstName").send_keys("youssef")
    driver.find_element(By.ID, "LastName").send_keys("Alkashif")
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys("Gamil20/20")
    driver.find_element(By.ID, "ConfirmPassword").send_keys("Gamil20/20")
    driver.find_element(By.ID, "register-button").click()

    message = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "result"))).text
    assert "Your registration completed" in message, f"Unexpected message: {message}"

    driver.find_element(By.CLASS_NAME, "register-continue-button").click()
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")

    header_email = driver.find_element(By.CSS_SELECTOR, ".header-links .account").text
    assert header_email == email, f"Expected header email {email}, got {header_email}"

    driver.find_element(By.CLASS_NAME, "ico-logout").click()


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
