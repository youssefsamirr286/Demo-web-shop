"""
Scenario 4: Shopping Cart Management & Discounts (/cart)
TC-16 PASS | TC-17 PASS | TC-18 PASS | TC-19 NEG/FAIL | TC-20 NEG/FAIL
"""
import re
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from conftest import add_product_to_cart, go_to_cart


@pytest.fixture(autouse=True)
def clear_cart(driver):
    driver.get("https://demowebshop.tricentis.com/")
    driver.delete_all_cookies()


def money(text):
    return float(re.sub(r"[^\d.]", "", text))


def test_4_1_update_item_quantity(driver):
    add_product_to_cart(driver, "health")
    go_to_cart(driver)
    unit_price = money(driver.find_element(By.CSS_SELECTOR, "span.product-unit-price").text)

    qty = driver.find_element(By.CSS_SELECTOR, "input.qty-input")
    qty.clear()
    qty.send_keys("3")
    driver.find_element(By.NAME, "updatecart").click()

    WebDriverWait(driver, 10).until(
        lambda d: money(d.find_element(By.CSS_SELECTOR, "span.product-subtotal").text)
        == round(unit_price * 3, 2)
    )
    line_total = money(driver.find_element(By.CSS_SELECTOR, "span.product-subtotal").text)
    cart_subtotal = money(
        driver.find_element(
            By.CSS_SELECTOR, "table.cart-total tr:first-child span.product-price"
        ).text
    )
    assert line_total == round(unit_price * 3, 2)
    assert cart_subtotal == round(unit_price * 3, 2)


def test_4_2_remove_item_from_cart(driver):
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


def test_4_3_estimate_shipping(driver):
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


def test_4_4_invalid_coupon_code(driver):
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


def test_4_5_checkout_without_terms(driver):
    add_product_to_cart(driver, "health")
    go_to_cart(driver)

    driver.find_element(By.ID, "checkout").click()

    modal = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "terms-of-service-warning-box"))
    )
    text = modal.text.strip()
    if text:
        pytest.fail(f"TC-20 NEG/FAIL: Checkout blocked with modal warning: '{text}'")
    assert "/login" in driver.current_url or "/onepagecheckout" in driver.current_url


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
