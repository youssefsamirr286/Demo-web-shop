"""
Test 2.1 (TC-06) | PASS | Search with valid product keyword
Input / Action: Enter "Laptop" in search bar and click Search.
Expected Result: Displays matching product results (e.g., 14.1-inch Laptop).
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_2_1_search_valid_keyword(driver):
    driver.get(BASE_URL)

    # Locate the search box in the header
    search_box = driver.find_element(By.ID, "small-searchterms")
    search_box.clear()
    search_box.send_keys("Laptop")

    # Click the Search button
    search_button = driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button")
    search_button.click()

    # Wait for results page to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results"))
    )

    # Verify product results are displayed
    product_items = driver.find_elements(By.CSS_SELECTOR, ".product-item")
    assert len(product_items) > 0, "No product results found for 'Laptop'"

    # Verify at least one result contains "Laptop" in its title
    product_titles = [
        item.find_element(By.CSS_SELECTOR, ".product-title a").text
        for item in product_items
    ]
    assert any("Laptop" in title for title in product_titles), (
        f"No product with 'Laptop' in title found. Results: {product_titles}"
    )

    print(f"✅ Test 2.1 (TC-06) PASSED — Found {len(product_items)} result(s): {product_titles}")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
