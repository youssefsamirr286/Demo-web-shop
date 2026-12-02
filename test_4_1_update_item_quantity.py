import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from helpers import create_driver, add_product_to_cart, go_to_cart


def money(text):
    return float(re.sub(r"[^\d.]", "", text))


driver = create_driver()

try:
    print("----- TC-16 : Update item quantity in shopping cart -----")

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
    print("   PASSED ")
finally:
    driver.quit()
