from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

first_name = 'youssef'
Last_name = 'Alkashif'
password = 'Gamil20/20'
# Make a new email each run so registration never clashes with an old user
email = f"youssef_{int(time.time())}@example.com"
register_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"ico-register")))
register_link.click()

First_Name = driver.find_element(By.ID , "FirstName")
First_Name.send_keys(first_name)
Last_Name = driver.find_element(By.ID, "LastName")
Last_Name.send_keys(Last_name)
Email = driver.find_element(By.ID, "Email")
Email.send_keys(email)
password_field = driver.find_element(By.ID, "Password")
password_field.send_keys(password)
Confirm_password = driver.find_element(By.ID, "ConfirmPassword")
Confirm_password.send_keys(password)

Register_button = driver.find_element(By.ID, "register-button")
Register_button.click()

#Check the success message
message = driver.find_element(By.CLASS_NAME, "result").text
assert "Your registration completed" in message
driver.find_element(By.CLASS_NAME, "ico-logout").click()   # log out
print("   DONE: creating a test user")
print(" ----- TC_04: Log in and open My Account ----- ")

login_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login")))
login_link.click()
driver.find_element(By.ID, "Email").send_keys(email)
driver.find_element(By.ID, "Password").send_keys(password)
driver.find_element(By.CLASS_NAME, "login-button").click()

# The email in the header is the My Account link
driver.find_element(By.CSS_SELECTOR, ".header-links .account").click()
assert "/customer/info" in driver.current_url
title = driver.find_element(By.CLASS_NAME, "page-title").text
assert "My account" in title
print("   PASSED TC-04")

driver.find_element(By.CLASS_NAME, "ico-logout").click()

print(" ----- TC_05: Log in with wrong details ----- ")
print("     ##@ wrong password ##@")
wrong_password = "wrongBruno69"
login_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login")))
login_link.click()
driver.find_element(By.ID, "Email").send_keys(email)
driver.find_element(By.ID, "Password").send_keys(wrong_password)
driver.find_element(By.CLASS_NAME, "login-button").click()
error = driver.find_element(By.CLASS_NAME, "validation-summary-errors").text
#assert "Login was successful" in error   # TC_04 fails
#print("   PASSED")
try:
    assert "Login was successful" in error  # TC_04 fails
    print("   PASSED")
except AssertionError:
    print("   FAILED - expected 'Login was successful' but the page showed:")
    print("   " + error)

print("      ##@ unregistered email ##@")
login_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ico-login")))
login_link.click()
driver.find_element(By.ID, "Email").send_keys("nobody_" + email)
driver.find_element(By.ID, "Password").send_keys(password)
driver.find_element(By.CLASS_NAME, "login-button").click()

error = driver.find_element(By.CLASS_NAME, "validation-summary-errors").text
try:
    assert "Login was successful" in error  
    print("   PASSED")
except AssertionError:
    print("   FAILED - expected 'Login was successful' but the page showed:")
    print("   " + error)
