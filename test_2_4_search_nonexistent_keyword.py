"""
Test 2.4 (TC-09) | NEG/FAIL | Search with non-existent keyword
Input / Action: Enter "xyz123nonexistent" and click Search.
Expected Behavior: Returns zero items and displays
                   "No products were found that matched your criteria."
Test Outcome: Intentionally FAILS in pytest because no products are found.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL


def test_2_4_search_nonexistent_keyword(driver):
    driver.get(BASE_URL)

    # Enter a non-existent keyword
    search_box = driver.find_element(By.ID, "small-searchterms")
    search_box.clear()
    search_box.send_keys("xyz123nonexistent")

    # Click the Search button
    search_button = driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button")
    search_button.click()

    # Wait for search results page
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results"))
    )

    product_items = driver.find_elements(By.CSS_SELECTOR, ".product-item")
    no_result_msg = driver.find_elements(
        By.CSS_SELECTOR, ".search-results .no-result, .search-results .result"
    )
    msg_text = no_result_msg[0].text if no_result_msg else ""

    # Assert that products were found — this will FAIL for non-existent keywords
    assert len(product_items) > 0, (
        f"TC-09 NEG/FAIL: Expected product results for 'xyz123nonexistent', "
        f"but got 0 items with message: '{msg_text}'"
    )


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
