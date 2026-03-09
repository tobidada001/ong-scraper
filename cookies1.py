from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
import time
import json

from selenium.webdriver.support import expected_conditions as EC
import time
import json
from selenium.webdriver.chrome.service import Service

service = Service(executable_path="C:\\Users\\OLUWATOBI\\Downloads\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Navigate to the Jiji laptop page
driver.get("https://jiji.ng/computers-and-laptops?filter_attr_176_type=Laptop")

wait = WebDriverWait(driver, 30)

# Click on the "Sign In" or "Login" button (opens popup)
login_trigger = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '?auth=Login')]"))
)
login_trigger.click()

# Wait for "E-mail or Phone" option in the popup and click it
# email_phone_button = wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'E-mail or phone')]"))
# )

email_phone_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='E-mail or phone']]"))
)

email_phone_button.click()

# Wait for the input fields to appear
email_input = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'qa-login-field')]"))
)
email_input.send_keys("johnephraim2001@gmail.com")  # <-- Replace with your email

password_input = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[@type='password']"))
)
password_input.send_keys("john@001")  # <-- Replace with your password

# Click the Sign In button inside the modal
# sign_in_button = wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'SIGN IN')]"))
# )

sign_in_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'qa-login-submit')]"))
)

sign_in_button.click()

# Optional: wait a bit for login to fully complete
time.sleep(5)



# # Save cookies
# cookies = driver.get_cookies()
# with open('cookies.json', 'w') as file:
#     json.dump(cookies, file)

# print("✅ Login successful and cookies saved.")
# driver.quit()
