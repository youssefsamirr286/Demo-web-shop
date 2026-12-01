from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Firefox()
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

register_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"ico-register")))
register_link.click()

#data
first_name = 'youssef'
Last_name = 'Alkashif'
password = 'Gamil20/20'
# Make a new email each run so registration never clashes with an old user
email = f"youssef_{int(time.time())}@example.com"

print("----- TC-01 : Register a new user -----")

#interaction

gender = driver.find_element(By.ID, "gender-male")
gender.click()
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

# Click Continue and check we are back on the home page
driver.find_element(By.CLASS_NAME, "register-continue-button").click()
assert driver.current_url.rstrip("/") == ("https://demowebshop.tricentis.com")

# Check the logged-in email is shown in the header
header_email = driver.find_element(By.CSS_SELECTOR, ".header-links .account").text
assert header_email == email
print("   PASSED ")
# to logoutS
driver.find_element(By.CLASS_NAME, "ico-logout").click()

print(" ----- TC-02 : register with bad data -----")
print(" *** TC-02 : Register with existed email *** ")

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
error = driver.find_element(By.CLASS_NAME, "validation-summary-errors").text
assert "The specified email already exists" in error
print("   PASSED ")

print(' *** TC-03 : Register with password *** ')
register_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"ico-register")))
register_link.click()

First_Name = driver.find_element(By.ID , "FirstName")
First_Name.send_keys(first_name)
Last_Name = driver.find_element(By.ID, "LastName")
Last_Name.send_keys(Last_name)
Email = driver.find_element(By.ID, "Email")
Email.send_keys("other_"+ email)
password_field = driver.find_element(By.ID, "Password")
password_field.send_keys(password)
Confirm_password = driver.find_element(By.ID, "ConfirmPassword")
Confirm_password.send_keys("Different@999")

Register_button = driver.find_element(By.ID, "register-button")
Register_button.click()
error = driver.find_element(By.CSS_SELECTOR, "[data-valmsg-for='ConfirmPassword']").text
assert "do not match" in error
print("   PASSED ")

print("\nAll tests passed!, Alhamdulillah")
driver.quit()