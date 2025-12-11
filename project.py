from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

options = Options()
options.add_argument('--start-maximized')

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)

driver.get('https://quotes.toscrape.com/js/')
time.sleep(3)

login_button = driver.find_element(By.LINK_TEXT, 'Login')
login_button.click()
time.sleep(2)

username_input = driver.find_element(By.ID, 'username')
password_input = driver.find_element(By.ID, 'password')

username_input.send_keys('user')
password_input.send_keys('123')
time.sleep(2)

submit_button = driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
submit_button.click()
time.sleep(3)

quotes = driver.find_elements(By.CSS_SELECTOR, "div.quote span text")

print()

for quote in quotes:
    print(quote.text)
    
print()

driver.quit()