from selenium import webdriver
from selenium.webdriver.common.by import By

"""
Selenium is a better option for dynamic web pages
that require user interaction, such as clicking buttons,
filling out forms, or navigating through multiple pages.
"""

driver = webdriver.Firefox()
driver.maximize_window()

username = "standard_user"
password = "secret_sauce"

driver.get("https://www.saucedemo.com/")

username_field = driver.find_element(By.ID, "user-name")
password_field = driver.find_element(By.ID, "password")

username_field.send_keys(username)
password_field.send_keys(password)

login_button = driver.find_element(By.ID, "login-button")
assert not login_button.get_attribute("disabled")
login_button.click()