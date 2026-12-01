"""
Test 3.5 (TC-15) | NEG/FAIL | Add product with invalid quantity (0 or -1)
Input / Action: Set quantity to 0 and click Add to cart.
Expected Behavior: Error notification displays "Quantity should be positive" and cart stays unchanged.
Test Outcome: Intentionally FAILS in pytest because invalid quantity is rejected.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_3_5_invalid_quantity(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL + "141-inch-laptop")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

    qty = driver.find_element(By.CSS_SELECTOR, "input.qty-input")
    qty.clear()
    qty.send_keys("0")
    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    bar = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "bar-notification"))
    )
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    if "error" in (bar.get_attribute("class") or "") or "Quantity should be positive" in message:
        pytest.fail(f"TC-15 NEG/FAIL: Invalid quantity rejected with message: '{message}'")

    after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))
    assert after > before


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
