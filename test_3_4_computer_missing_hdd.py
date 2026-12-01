"""
Test 3.4 (TC-14) | NEG/FAIL | Add 'Build your own computer' without choosing HDD
Input / Action: Click Add to cart without selecting an HDD option.
Expected Behavior: Error notification bar displays "Please select HDD" and cart stays unchanged.
Test Outcome: Intentionally FAILS in pytest because required HDD validation rejects it.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_3_4_computer_missing_hdd(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL + "build-your-own-computer")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))
    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    bar = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "bar-notification"))
    )
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    if "error" in (bar.get_attribute("class") or ""):
        pytest.fail(f"TC-14 NEG/FAIL: Add to cart blocked with error: '{message}'")

    after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))
    assert after == before + 1


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
