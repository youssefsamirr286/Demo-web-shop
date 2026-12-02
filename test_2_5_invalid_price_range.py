import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/search")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
exit_code = 0

try:
    print("----- TC-10 : Advanced search with invalid price range (From > To) -----")

    search_input = wait.until(EC.presence_of_element_located((By.ID, "Q")))
    search_input.clear()
    search_input.send_keys("Computer")

    adv_checkbox = driver.find_element(By.ID, "As")
    if not adv_checkbox.is_selected():
        adv_checkbox.click()

    wait.until(EC.visibility_of_element_located((By.ID, "Pf")))

    price_from = driver.find_element(By.ID, "Pf")
    price_from.clear()
    price_from.send_keys("2000")

    price_to = driver.find_element(By.ID, "Pt")
    price_to.clear()
    price_to.send_keys("100")

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-button").click()
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results")))

    product_items = driver.find_elements(By.CSS_SELECTOR, ".product-item")
    no_result_msg = driver.find_elements(
        By.CSS_SELECTOR, ".search-results .no-result, .search-results .result"
    )
    msg_text = no_result_msg[0].text.strip() if no_result_msg else ""

    if len(product_items) == 0:
        print(f"   FAILED - Invalid price range (2000 to 100): '{msg_text}'")
        exit_code = 1
    else:
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
