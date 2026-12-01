"""
Test 1.2 (TC-02) | NEG/FAIL | Register with an already existing email
Input / Action: Register a user, log out, then attempt to register again with the same email.
Expected Behavior: Rejects registration with "The specified email already exists".
Test Outcome: Intentionally FAILS in pytest because duplicate email registration is rejected.
"""

import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_1_2_register_existing_email(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 10)
    email = f"youssef_{int(time.time() * 1000)}@example.com"

    # First registration to ensure the email exists
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register"))).click()
    driver.find_element(By.ID, "FirstName").send_keys("youssef")
    driver.find_element(By.ID, "LastName").send_keys("Alkashif")
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys("Gamil20/20")
    driver.find_element(By.ID, "ConfirmPassword").send_keys("Gamil20/20")
    driver.find_element(By.ID, "register-button").click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "result")))
    driver.find_element(By.CLASS_NAME, "ico-logout").click()

    # Attempt duplicate registration
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register"))).click()
    driver.find_element(By.ID, "FirstName").send_keys("youssef")
    driver.find_element(By.ID, "LastName").send_keys("Alkashif")
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys("Gamil20/20")
    driver.find_element(By.ID, "ConfirmPassword").send_keys("Gamil20/20")
    driver.find_element(By.ID, "register-button").click()

    errors = driver.find_elements(By.CLASS_NAME, "validation-summary-errors")
    if errors and errors[0].text.strip():
        pytest.fail(f"TC-02 NEG/FAIL: Registration rejected: '{errors[0].text.strip()}'")

    result_msg = driver.find_element(By.CLASS_NAME, "result").text
    assert "Your registration completed" in result_msg


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
