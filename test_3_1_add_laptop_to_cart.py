from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/141-inch-laptop")
driver.maximize_window()
driver.implicitly_wait(10)

wait = WebDriverWait(driver, 10)

try:
    print("----- TC-11 : Add 14.1-inch Laptop to cart -----")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    bar = wait.until(EC.visibility_of_element_located((By.ID, "bar-notification")))
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    wait.until(
        lambda d: int(d.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()")) == before + 1
    )
    after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

    assert "success" in bar.get_attribute("class")
    assert "added to your shopping cart" in message
    assert after == before + 1
    print("   PASSED ")
finally:
    driver.quit()
