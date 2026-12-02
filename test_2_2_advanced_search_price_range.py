import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/search")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    print("----- TC-07 : Advanced search with price range filter -----")

    search_input = wait.until(EC.presence_of_element_located((By.ID, "Q")))
    search_input.clear()
    search_input.send_keys("Computer")

    adv_checkbox = driver.find_element(By.ID, "As")
    if not adv_checkbox.is_selected():
        adv_checkbox.click()

    wait.until(EC.visibility_of_element_located((By.ID, "Pf")))

    price_from = driver.find_element(By.ID, "Pf")
    price_from.clear()
    price_from.send_keys("500")

    price_to = driver.find_element(By.ID, "Pt")
    price_to.clear()
    price_to.send_keys("1500")

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-button").click()
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results")))

    product_items = driver.find_elements(By.CSS_SELECTOR, ".product-item")
    assert len(product_items) > 0, "No products found for 'Computer' in range 500-1500"

    for item in product_items:
        price_text = item.find_element(By.CSS_SELECTOR, ".actual-price").text
        price_value = float(re.sub(r"[^\d.]", "", price_text))
        assert 500.00 <= price_value <= 1500.00

    print("   PASSED ")
finally:
    driver.quit()
