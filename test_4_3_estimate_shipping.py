"""
Test 4.3 (TC-18) | PASS | Estimate shipping in shopping cart
Input / Action: Select United States / New York, enter zip 10001, and click Estimate shipping.
Expected Result: Displays Ground, Next Day Air, and 2nd Day Air shipping options.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL, add_product_to_cart, go_to_cart


def test_4_3_estimate_shipping(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()

    add_product_to_cart(driver, "health")
    go_to_cart(driver)
    wait = WebDriverWait(driver, 10)

    Select(driver.find_element(By.ID, "CountryId")).select_by_visible_text("United States")
    state = driver.find_element(By.ID, "StateProvinceId")
    wait.until(lambda d: len(Select(state).options) > 1)
    Select(state).select_by_visible_text("New York")
    driver.find_element(By.ID, "ZipPostalCode").send_keys("10001")
    driver.find_element(By.CSS_SELECTOR, "input.estimate-shipping-button").click()

    results = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".shipping-results"))
    )
    wait.until(lambda d: "Ground" in results.text)
    for method in ("Ground", "Next Day Air", "2nd Day Air"):
        assert method in results.text, f"{method} missing from: {results.text}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
