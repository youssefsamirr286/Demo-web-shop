from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://demowebshop.tricentis.com"

driver = webdriver.Firefox()
driver.maximize_window()
driver.implicitly_wait(10)   # wait up to 10 seconds whenever we look for an element


print("TC-11: Add 14.1-inch Laptop to the cart")
driver.get(URL + "/141-inch-laptop")

# Read the cart counter before. It looks like "(0)", so remove the brackets
before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

addChart = driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button")
addChart.click()
bar = driver.find_element(By.ID, "bar-notification")
message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

try:
    assert "success" in bar.get_attribute("class"), "notification bar is not green"
    assert "added to your shopping cart" in message, "wrong message: " + message
    assert after == before + 1, "cart counter went from " + str(before) + " to " + str(after)
    print("   PASSED")
except AssertionError as e:
    print("   FAILED - " + str(e))


print("TC-12: Add 'Build your own computer' with options")
driver.get(URL + "/build-your-own-computer")

# Pick Processor and RAM from the dropdowns, and HDD from the radio buttons
driver.find_element(By.XPATH, "//option[contains(text(),'2.5 GHz')]").click()
driver.find_element(By.XPATH, "//option[contains(text(),'8GB')]").click()
driver.find_element(By.XPATH, "//label[contains(text(),'400 GB')]").click()
driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text

# Open the cart and look at the row for this product
driver.get(URL + "/cart")
row = driver.find_element(By.XPATH, "//tr[contains(@class,'cart-item-row')][.//a[contains(text(),'Build your own computer')]]")
row_text = row.text
price = float(row.find_element(By.CLASS_NAME, "product-unit-price").text)

try:
    assert "added to your shopping cart" in message, "wrong message: " + message
    assert "2.5 GHz" in row_text, "Processor choice not in cart"
    assert "8GB" in row_text, "RAM choice not in cart"
    assert "400 GB" in row_text, "HDD choice not in cart"
    assert price > 1200, "price did not go up from the base price 1200.00, it is " + str(price)
    print("   PASSED (cart price is " + str(price) + ")")
except AssertionError as e:
    print("   FAILED - " + str(e))


print("TC-13: Add 'Black & White Diamond Heart' to the Wishlist")
driver.get(URL + "/black-white-diamond-heart")

before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()"))

driver.find_element(By.CSS_SELECTOR, "input.add-to-wishlist-button").click()

message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .wishlist-qty").text.strip("()"))

try:
    assert "added to your wishlist" in message, "wrong message: " + message
    assert after == before + 1, "wishlist counter went from " + str(before) + " to " + str(after)
    print("   PASSED")
except AssertionError as e:
    print("   FAILED - " + str(e))



print("TC-14: Add 'Build your own computer' without choosing HDD")
driver.get(URL + "/build-your-own-computer")

before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

# We do not touch the HDD radio buttons. Just click Add to cart
driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

bar = driver.find_element(By.ID, "bar-notification")
message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

try:
    assert "error" in bar.get_attribute("class"), "notification bar is not red"
    assert "Please select HDD" in message, "wrong message: " + message
    assert after == before, "cart counter changed from " + str(before) + " to " + str(after)
    print("   PASSED")
except AssertionError as e:
    print("   FAILED - " + str(e))



print("TC-15a: Add 14.1-inch Laptop with quantity 0")
driver.get(URL + "/141-inch-laptop")

before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

qty = driver.find_element(By.CSS_SELECTOR, "input.qty-input")
qty.clear()
qty.send_keys("0")
driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

try:
    assert "Quantity should be positive" in message, "wrong message: " + message
    assert after == before, "cart counter changed from " + str(before) + " to " + str(after)
    print("   PASSED")
except AssertionError as e:
    print("   FAILED - " + str(e))

print("TC-15b: Add 14.1-inch Laptop with quantity -1")
driver.get(URL + "/141-inch-laptop")

before = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

qty = driver.find_element(By.CSS_SELECTOR, "input.qty-input")
qty.clear()
qty.send_keys("-1")
driver.find_element(By.CSS_SELECTOR, "input.add-to-cart-button").click()

message = driver.find_element(By.CSS_SELECTOR, "#bar-notification .content").text
after = int(driver.find_element(By.CSS_SELECTOR, ".header-links .cart-qty").text.strip("()"))

try:
    assert "Quantity should be positive" in message, "wrong message: " + message
    assert after == before, "cart counter changed from " + str(before) + " to " + str(after)
    print("   PASSED")
except AssertionError as e:
    print("   FAILED - " + str(e))


print("\nFinished.")
driver.quit()