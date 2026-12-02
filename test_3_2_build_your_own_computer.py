from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/build-your-own-computer")
driver.maximize_window()
driver.implicitly_wait(10)

wait = WebDriverWait(driver, 10)

try:
    print("----- TC-12 : Add 'Build your own computer' with options -----")

    driver.find_element(By.XPATH, "//option[contains(text(),'2.5 GHz')]").click()
    driver.find_element(By.XPATH, "//option[contains(text(),'8GB')]").click()
    driver.find_element(By.XPATH, "//label[contains(text(),'400 GB')]").click()
    driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#bar-notification.success")))
    message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
    assert "added to your shopping cart" in message

    driver.get("https://demowebshop.tricentis.com/cart")
    row = driver.find_element(
        By.XPATH,
        "//tr[contains(@class,'cart-item-row')][.//a[contains(text(),'Build your own computer')]]",
    )
    row_text = row.text
    price = float(row.find_element(By.CLASS_NAME, "product-unit-price").text)

    assert "2.5 GHz" in row_text
    assert "8GB" in row_text
    assert "400 GB" in row_text
    assert price > 1200
    print("   PASSED ")
finally:
    driver.quit()
