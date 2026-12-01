"""
Test 4.4 (TC-19) | NEG/FAIL | Apply invalid discount coupon code
Input / Action: Enter "FAKECODE99" in discount coupon field and click Apply coupon.
Expected Behavior: Rejects coupon code with error message.
Test Outcome: Intentionally FAILS in pytest because invalid coupon is rejected.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL, add_product_to_cart, go_to_cart


def test_4_4_invalid_coupon_code(driver):
    driver.get(BASE_URL)
    driver.delete_all_cookies()

    add_product_to_cart(driver, "health")
    go_to_cart(driver)

    driver.find_element(By.NAME, "discountcouponcode").send_keys("FAKECODE99")
    driver.find_element(By.NAME, "applydiscountcouponcode").click()

    msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".coupon-box .message"))
    ).text.strip()
    if "couldn" in msg and "applied" in msg:
        pytest.fail(f"TC-19 NEG/FAIL: Coupon rejected with message: '{msg}'")
    assert "applied" in msg.lower(), "TC-19 NEG/FAIL: Coupon was not applied"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
