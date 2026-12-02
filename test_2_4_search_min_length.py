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
    print("----- TC-09 : Search with query shorter than 3 characters -----")

    search_box = driver.find_element(By.ID, "small-searchterms")
    search_box.clear()
    search_box.send_keys("ab")

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button").click()
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results")))

    warning = driver.find_elements(By.CSS_SELECTOR, ".search-results .warning, .search-results .result")
    msg_text = warning[0].text.strip() if warning else ""

    if "minimum length" in msg_text.lower() or len(driver.find_elements(By.CSS_SELECTOR, ".product-item")) == 0:
        print(f"   FAILED - {msg_text}")
        exit_code = 1
    else:
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
