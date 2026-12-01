"""
Test 1.5 (TC-05) | NEG/FAIL | Log in with wrong credentials
Input / Action: Attempt to log in with an unregistered email / wrong password.
Expected Behavior: Rejects login with validation summary error.
Test Outcome: Intentionally FAILS in pytest because login is rejected.
"""

import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_1_5_login_wrong_details(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login"))).click()

    driver.find_element(By.ID, "Email").send_keys(f"nobody_{int(time.time() * 1000)}@example.com")
    driver.find_element(By.ID, "Password").send_keys("wrongBruno69")
    driver.find_element(By.CLASS_NAME, "login-button").click()

    errors = driver.find_elements(By.CLASS_NAME, "validation-summary-errors")
    if errors and errors[0].text.strip():
        pytest.fail(f"TC-05 NEG/FAIL: Login rejected: '{errors[0].text.strip()}'")

    account_links = driver.find_elements(By.CSS_SELECTOR, ".header-links .account")
    assert len(account_links) > 0, "TC-05 NEG/FAIL: Login did not succeed"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
