"""
Test 2.3 (TC-08) | PASS | Sort category products by price
Input / Action: Navigate to Books and select Sort by: Price: Low to High.
Expected Result: Products reorder in ascending price order.
"""

import re
import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_2_3_sort_books_by_price_ascending(driver):
    driver.get(BASE_URL + "books")

    # Wait for the product grid to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".product-grid"))
    )

    # Select "Price: Low to High" from the sort dropdown
    sort_dropdown = Select(driver.find_element(By.ID, "products-orderby"))
    sort_dropdown.select_by_visible_text("Price: Low to High")

    # Wait for the page to reload/re-sort
    time.sleep(3)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".product-grid"))
    )

    # Extract all product prices
    price_elements = driver.find_elements(By.CSS_SELECTOR, ".actual-price")
    prices = [float(re.sub(r"[^\d.]", "", el.text)) for el in price_elements]

    assert len(prices) > 0, "No products found on the Books page"

    # Verify prices are in ascending order
    for i in range(len(prices) - 1):
        assert prices[i] <= prices[i + 1], (
            f"Prices are NOT in ascending order: {prices[i]} > {prices[i + 1]}. "
            f"Full price list: {prices}"
        )

    print(f"✅ Test 2.3 (TC-08) PASSED — Prices in ascending order: {prices}")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
