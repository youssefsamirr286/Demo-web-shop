"""
Test 2.5 (TC-10) | NEG/FAIL | Submit empty search query
Input / Action: Leave search box blank and click Search.
Expected Behavior: Triggers browser/JS alert "Please enter some search keyword"
                   and blocks search.
Test Outcome: Intentionally FAILS in pytest because the empty search is blocked by JS alert.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from conftest import BASE_URL


def test_2_5_empty_search_triggers_alert(driver):
    driver.get(BASE_URL)

    # Clear the search box to make sure it is empty
    search_box = driver.find_element(By.ID, "small-searchterms")
    search_box.clear()

    # Click the Search button with empty input
    search_button = driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button")
    search_button.click()

    # Check if the JS alert blocked the search, dismiss it, and fail the test
    try:
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert_text = alert.text
        alert.accept()
        pytest.fail(
            f"TC-10 NEG/FAIL: Empty search was blocked by JS alert: '{alert_text}'"
        )
    except TimeoutException:
        pass

    # If no alert appeared, verify navigation to /search
    assert "/search" in driver.current_url, (
        f"TC-10 NEG/FAIL: Search did not navigate to /search (current URL: {driver.current_url})"
    )


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
