"""
Test 4.2 (TC-17) | PASS | Remove item from shopping cart
Input / Action: Add 2 products to cart, check Remove on the first item, and click Update shopping cart.
Expected Result: Cart row count drops to 1 and header cart counter shows (1).
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from conftest import BASE_URL, add_product_to_cart, go_to_cart


def test_4_2_remove_item_from_cart(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()

    add_product_to_cart(driver, "health")
    add_product_to_cart(driver, "computing-and-internet")
    go_to_cart(driver)
    rows_before = len(driver.find_elements(By.CSS_SELECTOR, "tr.cart-item-row"))
    assert rows_before == 2

    driver.find_elements(By.NAME, "removefromcart")[0].click()
    driver.find_element(By.NAME, "updatecart").click()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(By.CSS_SELECTOR, "tr.cart-item-row")) == 1
    )
    counter = driver.find_element(By.CSS_SELECTOR, ".cart-qty").text
    assert counter == "(1)", f"Cart counter expected (1) but was {counter}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
