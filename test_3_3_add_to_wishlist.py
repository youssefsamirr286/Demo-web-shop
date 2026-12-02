from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/black-white-diamond-heart")
driver.maximize_window()
driver.implicitly_wait(10)

wait = WebDriverWait(driver, 10)

try:
    print("----- TC-13 : Add 'Black & White Diamond Heart' to Wishlist -----")

    before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()"))

    driver.find_element(By.CSS_SELECTOR, "input.add-to-wishlist-button").click()

    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#bar-notification.success")))
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    wait.until(
        lambda d: int(d.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()")) == before + 1
    )
    after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()"))

    assert "added to your wishlist" in message
    assert after == before + 1
    print("   PASSED ")
finally:
    driver.quit()
