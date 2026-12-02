from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from helpers import create_driver, add_product_to_cart, go_to_cart

driver = create_driver()
wait = WebDriverWait(driver, 10)

try:
    print("----- TC-18 : Estimate shipping in shopping cart -----")

    add_product_to_cart(driver, "health")
    go_to_cart(driver)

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
        assert method in results.text

    print("   PASSED ")
finally:
    driver.quit()
