import re
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/books")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    print("----- TC-08 : Sort category products by price -----")

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".product-grid")))

    sort_dropdown = Select(driver.find_element(By.ID, "products-orderby"))
    sort_dropdown.select_by_visible_text("Price: Low to High")

    time.sleep(3)
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".product-grid")))

    price_elements = driver.find_elements(By.CSS_SELECTOR, ".actual-price")
    prices = [float(re.sub(r"[^\d.]", "", el.text)) for el in price_elements]
    assert len(prices) > 0, "No products found on the Books page"

    for i in range(len(prices) - 1):
        assert prices[i] <= prices[i + 1], f"Prices not ascending: {prices}"

    print("   PASSED ")
finally:
    driver.quit()
