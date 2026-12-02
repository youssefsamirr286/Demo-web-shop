from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    print("----- TC-06 : Search with valid product keyword -----")

    search_box = driver.find_element(By.ID, "small-searchterms")
    search_box.clear()
    search_box.send_keys("Laptop")

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button").click()

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results")))

    product_items = driver.find_elements(By.CSS_SELECTOR, ".product-item")
    assert len(product_items) > 0, "No product results found for 'Laptop'"

    product_titles = [
        item.find_element(By.CSS_SELECTOR, ".product-title a").text
        for item in product_items
    ]
    assert any("Laptop" in title for title in product_titles)
    print("   PASSED ")
finally:
    driver.quit()
