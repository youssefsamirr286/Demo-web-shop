"""
Test 3.3 (TC-13) | PASS | Add 'Black & White Diamond Heart' to Wishlist
Input / Action: Open product page and click Add to wishlist.
Expected Result: Notification confirms addition and wishlist counter increments by 1.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_3_3_add_to_wishlist(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL + "black-white-diamond-heart")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()"))

    driver.find_element(By.CSS_SELECTOR, "input.add-to-wishlist-button").click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#bar-notification.success"))
    )
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    WebDriverWait(driver, 10).until(
        lambda d: int(d.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()")) == before + 1
    )
    after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()"))

    assert "added to your wishlist" in message, f"Wrong message: {message}"
    assert after == before + 1, f"Wishlist counter went from {before} to {after}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
