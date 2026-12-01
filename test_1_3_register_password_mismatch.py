"""
Test 1.3 (TC-03) | NEG/FAIL | Register with mismatched passwords
Input / Action: Enter different values in Password and ConfirmPassword and click Register.
Expected Behavior: Rejects registration with "The password and confirmation password do not match.".
Test Outcome: Intentionally FAILS in pytest because password confirmation validation rejects it.
"""

import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_1_3_register_password_mismatch(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-register"))).click()

    email = f"mismatch_{int(time.time() * 1000)}@example.com"
    driver.find_element(By.ID, "FirstName").send_keys("youssef")
    driver.find_element(By.ID, "LastName").send_keys("Alkashif")
    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys("Gamil20/20")
    driver.find_element(By.ID, "ConfirmPassword").send_keys("Different@999")
    driver.find_element(By.ID, "register-button").click()

    errors = driver.find_elements(By.CSS_SELECTOR, "[data-valmsg-for='ConfirmPassword']")
    if errors and errors[0].text.strip():
        pytest.fail(f"TC-03 NEG/FAIL: Registration rejected: '{errors[0].text.strip()}'")

    result_msg = driver.find_element(By.CLASS_NAME, "result").text
    assert "Your registration completed" in result_msg


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
