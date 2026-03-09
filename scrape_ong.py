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
driver.get("https://ong.ng/a-BxjtOjy0j7tyUcdQnmhOLiZpKvEi-vitamin-b3-body-oil-200ml.html?lid=xkYgIh7Eg5wRwnKj")

# wait = WebDriverWait(driver, 30)

time.sleep(10)

file_name = 'ong_link_lists.csv'
file_exists = os.path.isfile(file_name)

for _ in range(10):
    driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
    time.sleep(10)  # adjust if needed
    


container = driver.find_element(By.ID, "similar_container")
products = container.find_elements(By.CLASS_NAME, "product__container")

print('All products found are: ', products)
all_product_data = []

for product in products:
    try:
        anchor = product.find_element(By.CSS_SELECTOR, 'a.product__item')
        link = anchor.get_attribute('href')

        img_tag = product.find_element(By.CSS_SELECTOR, '.product__image img')
        image_url = img_tag.get_attribute('src')

        price = product.find_element(By.CSS_SELECTOR, '.product__title').text
        description = product.find_element(By.CSS_SELECTOR, '.product__description').text
        location = product.find_element(By.CSS_SELECTOR, '.product__location').text

        # Get all tags (e.g. Foreign Used, Automatic, etc.)
        tag_elements = product.find_elements(By.CSS_SELECTOR, '.product__tags span')
        tags = [tag.text for tag in tag_elements if tag.text]

        # Store in dictionary
        product_info = {
            'URL': link,
        }
        print('Product: ', product_info)

        all_product_data.append(product_info)
    except Exception as e:
        print("Error parsing product:", e)
        continue
    
with open('ong_link_lists.csv', 'w') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=['URL'])
    # writer = csv.DictWriter(csvfile, fieldnames=['URL', 'PRICE', 'TITLE'])
    if not file_exists:
        writer.writeheader()
    
    writer.writerows(all_product_data)
    
    
    