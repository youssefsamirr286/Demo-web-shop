"""
Test 2.2 (TC-07) | PASS | Advanced search with price range filter
Input / Action: Search "Computer", enable Advanced search, set Price From 500 to 1500.
Expected Result: Filters results to items priced strictly between 500.00 and 1500.00.
"""

import re
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_2_2_advanced_search_price_filter(driver):
    driver.get(BASE_URL + "search")

    # Enter search keyword in the main search box (id="Q")
    search_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "Q"))
    )
    search_input.clear()
    search_input.send_keys("Computer")

    # Enable Advanced Search checkbox (id="As")
    adv_checkbox = driver.find_element(By.ID, "As")
    if not adv_checkbox.is_selected():
        adv_checkbox.click()

    # Wait for the advanced search options panel to become visible
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "Pf"))
    )

    # Set Price From = 500
    price_from = driver.find_element(By.ID, "Pf")
    price_from.clear()
    price_from.send_keys("500")

    # Set Price To = 1500
    price_to = driver.find_element(By.ID, "Pt")
    price_to.clear()
    price_to.send_keys("1500")

    # Click the Search button on the search page
    search_btn = driver.find_element(By.CSS_SELECTOR, "input.button-1.search-button")
    search_btn.click()

    # Wait for search results
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results"))
    )

    # Get all product items
    product_items = driver.find_elements(By.CSS_SELECTOR, ".product-item")
    assert len(product_items) > 0, (
        "No products found for 'Computer' in price range 500–1500"
    )

    # Verify every product's price is between 500.00 and 1500.00
    for item in product_items:
        price_text = item.find_element(By.CSS_SELECTOR, ".actual-price").text
        price_value = float(re.sub(r"[^\d.]", "", price_text))
        assert 500.00 <= price_value <= 1500.00, (
            f"Product price {price_value} is outside the range 500–1500"
        )

    print(f"✅ Test 2.2 (TC-07) PASSED — All {len(product_items)} product(s) are priced between 500 and 1500")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
