import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 5)
exit_code = 0

try:
    print("----- TC-10 : Submit empty search query -----")

    search_box = driver.find_element(By.ID, "small-searchterms")
    search_box.clear()

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button").click()

    try:
        wait.until(EC.alert_is_present())
        alert = driver.switch_to.alert
        alert_text = alert.text
        alert.accept()
        print(f"   FAILED - Empty search blocked by JS alert: '{alert_text}'")
        exit_code = 1
    except TimeoutException:
        assert "/search" in driver.current_url
        print("   PASSED ")
finally:
    driver.quit()

sys.exit(exit_code)
