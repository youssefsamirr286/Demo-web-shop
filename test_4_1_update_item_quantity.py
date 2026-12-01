"""
Test 4.1 (TC-16) | PASS | Update item quantity in shopping cart
Input / Action: Add product to cart, set quantity to 3, and click Update shopping cart.
Expected Result: Line total and cart subtotal update to 3x unit price.
"""

import re
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from conftest import BASE_URL, add_product_to_cart, go_to_cart


def _money(text):
    return float(re.sub(r"[^\d.]", "", text))


def test_4_1_update_item_quantity(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()

    add_product_to_cart(driver, "health")
    go_to_cart(driver)
    unit_price = _money(driver.find_element(By.CSS_SELECTOR, "span.product-unit-price").text)

    qty = driver.find_element(By.CSS_SELECTOR, "input.qty-input")
    qty.clear()
    qty.send_keys("3")
    driver.find_element(By.NAME, "updatecart").click()

    WebDriverWait(driver, 10).until(
        lambda d: _money(d.find_element(By.CSS_SELECTOR, "span.product-subtotal").text)
        == round(unit_price * 3, 2)
    )
    line_total = _money(driver.find_element(By.CSS_SELECTOR, "span.product-subtotal").text)
    cart_subtotal = _money(
        driver.find_element(
            By.CSS_SELECTOR, "table.cart-total tr:first-child span.product-price"
        ).text
    )
    assert line_total == round(unit_price * 3, 2)
    assert cart_subtotal == round(unit_price * 3, 2)


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
