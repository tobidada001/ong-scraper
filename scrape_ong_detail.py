from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options
import json, time, csv, os
import re
options = webdriver.ChromeOptions()
service = Service(executable_path="C:\\Users\\OLUWATOBI\\Downloads\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
    


list_of_details = []    

file_name = 'ong_washing_machines.csv'
file_exists = os.path.isfile(file_name)



with open('ong_link_lists.csv', 'r', newline='\n', encoding='utf-8') as csvfile:
    count = 1
    for link in csvfile:
        driver.get(link)
        
        
        try:
            time.sleep(7)
            contact_button = driver.find_element(By.CSS_SELECTOR, '.b-show-contact.h-mr-5')
            contact_button.click()
            time.sleep(2)  # Wait a bit for number to reveal
            contact_number = contact_button.text.strip()
            # print('Phone number: ', contact_number)
        
            product_title = driver.find_element(By.CSS_SELECTOR, 'h1[itemprop="name"]').text.strip()
            # print('The title is: ', product_title)

            price = driver.find_element(By.CSS_SELECTOR, '[itemprop="price"]').text.strip()
            location = driver.find_element(By.CSS_SELECTOR, '.details__location span').text.strip()
            
            try:
                seller_image_url = driver.find_element(By.CSS_SELECTOR, '.details__feedback picture img').get_attribute('src')
            except:
                seller_image_url = ''
            
            
            images = []
            image_elements = driver.find_elements(By.CSS_SELECTOR, '.details__images__item img')
            for img in image_elements:
                src = img.get_attribute('src')
                if src:
                    images.append(src)

            # Extract Attributes (Type, Grains, Weight, etc.)
            attributes = {}
            attribute_blocks = driver.find_elements(By.CSS_SELECTOR, '.details__description.grid > div')
            for i in range(0, len(attribute_blocks), 1):
                try:
                    title = attribute_blocks[i].find_element(By.CLASS_NAME, 'details__description__attribute-title').text.strip()
                    value = attribute_blocks[i].find_element(By.CLASS_NAME, 'details__description__attribute-value').text.strip()
                    attributes[title] = value
                except:
                    continue

            # Extract Tags
            tags = []
            tag_elements = driver.find_elements(By.CSS_SELECTOR, '.b-advert-item-tags a')
            tags = [tag.text.strip() for tag in tag_elements]

            # Seller Info
            try:
                seller_name = driver.find_element(By.CSS_SELECTOR, '.details__feedback p').text.strip()
                
                # feedback_text = driver.find_element(By.CSS_SELECTOR, '.details__feedback a').text.strip()
            except:
                seller_name = ""
                # feedback_text = ""

            # Output
            product_data = {
                "title": product_title, "price": price, "location": location, "contact_number": contact_number, "images": images, 
                "attributes": attributes, "tags": tags, "seller_name": seller_name, "seller_image_url" : seller_image_url     
            }
            
            # print(product_data)
            
            with open(file_name, 'a') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=['title', 'price', 'location', 'contact_number', 'images', 'attributes', 'tags', 'seller_name', "seller_image_url"])
                if not file_exists:
                    writer.writeheader()
                
                # writer.writerow(list_of_details)
                writer.writerow(product_data)
            
            print('Success Count: ', count)
            count += 1
            
            # list_of_details.append(product_data)
            
        except Exception as e:
            print('Not found!!!')
            continue

        

driver.quit()

    