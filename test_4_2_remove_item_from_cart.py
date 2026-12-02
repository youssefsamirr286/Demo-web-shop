from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from helpers import create_driver, add_product_to_cart, go_to_cart

driver = create_driver()

try:
    print("----- TC-17 : Remove item from shopping cart -----")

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
    assert counter == "(1)"
    print("   PASSED ")
finally:
    driver.quit()
