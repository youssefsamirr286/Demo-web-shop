"""
Test 3.1 (TC-11) | PASS | Add 14.1-inch Laptop to cart
Input / Action: Open 14.1-inch Laptop product page and click Add to cart.
Expected Result: Green notification bar appears ("added to your shopping cart") and cart counter increments by 1.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_3_1_add_laptop_to_cart(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL + "141-inch-laptop")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    bar = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "bar-notification"))
    )
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    WebDriverWait(driver, 10).until(
        lambda d: int(d.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()")) == before + 1
    )
    after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

    assert "success" in bar.get_attribute("class"), "Notification bar is not green"
    assert "added to your shopping cart" in message, f"Wrong message: {message}"
    assert after == before + 1, f"Cart counter went from {before} to {after}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
