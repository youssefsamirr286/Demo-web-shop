import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-09 : Search with non-existent keyword -----")

    search_box = driver.find_element(By.ID, "small-searchterms")
    search_box.clear()
    search_box.send_keys("xyz123nonexistent")

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button").click()
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results")))

    product_items = driver.find_elements(By.CSS_SELECTOR, ".product-item")
    no_result_msg = driver.find_elements(
        By.CSS_SELECTOR, ".search-results .no-result, .search-results .result"
    )
    msg_text = no_result_msg[0].text if no_result_msg else ""

    if len(product_items) == 0:
        print(f"   FAILED - 0 items found ('{msg_text}')")
        exit_code = 1
    else:
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
