from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import json, time, csv, os
import re
options = webdriver.ChromeOptions()
service = Service(executable_path="C:\\Users\\OLUWATOBI\\Downloads\\chromedriver-win64\\chromedriver.exe")
#options.headless = True
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://jiji.ng/computers-and-laptops?filter_attr_176_type=Laptop")
base_url = "https://jiji.ng" 

wait = WebDriverWait(driver, 30)

# Click on the "Sign In" or "Login" button (opens popup)
login_trigger = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '?auth=Login')]"))
)
login_trigger.click()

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

sign_in_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'qa-login-submit')]"))
)

sign_in_button.click()

# Optional: wait a bit for login to fully complete
time.sleep(5)

# # Save cookies
# cookies = driver.get_cookies()



# time.sleep(5)
# itemz = []
# itemtarcount = 10
# previous_height = driver.execute_script("return document.body.scrollHeight")
# # to scrap the entire page use:
# # while True
# while itemtarcount > len(itemz):
#     driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#     time.sleep(2)  #
#     new_height = driver.execute_script("return document.body.scrollHeight")
#     if new_height == previous_height:
#         break
#     previous_height = new_height
    
#     textelements = []
#     wait = WebDriverWait(driver, 10)
#     elements = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//a[contains(@class, 'b-list-advert-base')]")))

#     for element in elements:
#         href = element.get_attribute("href")
#         full_url = href
#         jijipg = {'URLS':full_url}
#         textelements.append(jijipg)
        
    # itemz.extend(textelements)


# file_name = 'link_lists.csv'
# file_exists = os.path.isfile(file_name)

# with open(file_name, 'a', newline='', encoding='utf-8') as f:
#     writer = csv.DictWriter(f, fieldnames=['URLS'])

#     # Write header only if the file is newly created
#     if not file_exists:
#         writer.writeheader()

#     writer.writerows(itemz)     

# time.sleep(10)

    
# Visit the website
driver.get("https://jiji.ng/computers-and-laptops?filter_attr_176_type=Laptop")


time.sleep(5)
seller_info_list = []


file_name = 'seller_info.csv'
write_header = not os.path.exists(file_name)


with open('link_lists.csv', 'r') as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # Skip the header row if it exists
    for row in reader:
        seller_url = row[0]
        driver.get(seller_url)
        print(seller_url)
        time.sleep(15) 
 
        phone_number = driver.find_element(By.CSS_SELECTOR, '.qa-show-contact.cy-show-contact.js-show-contact.b-show-contact')
        SellerName = driver.find_element(By.CSS_SELECTOR, '.b-seller-block__name')
        laptopName = driver.find_element(By.CSS_SELECTOR, '.b-advert-title-inner.qa-advert-title.b-advert-title-inner--h1')
        Cost = driver.find_element(By.CSS_SELECTOR, '.qa-advert-price-view-value')
    
        
        try:
            SellerImage = driver.find_element(By.CSS_SELECTOR, 'b-seller-block__avatar')
            style = SellerImage.get_attribute("style")
            match = re.search(r'url\(["\']?(.*?)["\']?\)', style)
            if match:
                user_image_url = match.group(1)
            else:
                user_image_url = ''
        except Exception as e:
            user_image_url = ''
        
        
        
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", phone_number)
        phone_number.click()
        
        
      
        carousel = driver.find_element(By.CLASS_NAME, "VueCarousel-inner")
        driver.execute_script("arguments[0].scrollIntoView();", carousel)
        time.sleep(10)

        # Find all image tags inside the VueCarousel-inner
        images = carousel.find_elements(By.TAG_NAME, "img")
      
        image_urls = [img.get_attribute("src") for img in images if img.get_attribute("src")]


        jijipg = {
                        'SellName': SellerName.text,
                        'ProductName': laptopName.text,
                        'SellerImage': user_image_url,
                        'Price': Cost.text,
                        'phone': phone_number.text,
                        'images' :  image_urls
                    }
        # print(jijipg)
        seller_info_list.append(jijipg)
        
        file_name = 'seller_info.csv'

        with open(file_name, 'a+', newline='', encoding='utf-8') as f:
            fieldnames = ['SellName', 'ProductName', 'SellerImage', 'Price', 'phone', 'images']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            # writer.writeheader()
            
            if write_header:
                writer.writeheader()
                write_header = False  # Set to False after first write

            # writer.writerows(seller_info_list)
            writer.writerow(jijipg)


# Quit the browser
driver.quit()       
                

