"""
Test 3.2 (TC-12) | PASS | Configure 'Build your own computer' and add to cart
Input / Action: Select 2.5 GHz processor, 8GB RAM, and 400 GB HDD, then click Add to cart.
Expected Result: Product is added to cart with chosen options and updated price (> 1200.00).
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_3_2_build_your_own_computer(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()
    driver.get(BASE_URL + "build-your-own-computer")

    driver.find_element(By.XPATH, "//option[contains(text(),'2.5 GHz')]").click()
    driver.find_element(By.XPATH, "//option[contains(text(),'8GB')]").click()
    driver.find_element(By.XPATH, "//label[contains(text(),'400 GB')]").click()
    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#bar-notification.success"))
    )
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    assert "added to your shopping cart" in message, f"Wrong message: {message}"

    driver.get(BASE_URL + "cart")
    row = driver.find_element(
        By.XPATH,
        "//tr[contains(@class,'cart-item-row')][.//a[contains(text(),'Build your own computer')]]",
    )
    row_text = row.text
    price = float(row.find_element(By.CLASS_NAME, "product-unit-price").text)

    assert "2.5 GHz" in row_text, "Processor choice not in cart"
    assert "8GB" in row_text, "RAM choice not in cart"
    assert "400 GB" in row_text, "HDD choice not in cart"
    assert price > 1200, f"Price did not go up from base price 1200.00, it is {price}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
