"""
Test 4.5 (TC-20) | NEG/FAIL | Checkout without accepting Terms of Service
Input / Action: Click Checkout without checking the Terms of Service checkbox.
Expected Behavior: Blocks checkout and displays Terms of Service modal warning.
Test Outcome: Intentionally FAILS in pytest because checkout is blocked.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL, add_product_to_cart, go_to_cart


def test_4_5_checkout_without_terms(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()

    add_product_to_cart(driver, "health")
    go_to_cart(driver)

    driver.find_element(By.ID, "checkout").click()

    modal = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "terms-of-service-warning-box"))
    )
    text = modal.text.strip()
    if text:
        pytest.fail(f"TC-20 NEG/FAIL: Checkout blocked with modal warning: '{text}'")
    assert "/login" in driver.current_url or "/onepagecheckout" in driver.current_url


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
