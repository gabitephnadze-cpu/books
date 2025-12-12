import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd

# content = requests.get('https://books.toscrape.com/index.html')
# content.encoding = 'utf-8'
# soup = BeautifulSoup(content.text, 'html.parser')

# print('Scraping page 1...')

# prices_html = soup.find_all('p', class_='price_color')
# cleaned_prices = [float(i.text.strip('£')) for i in prices_html]

# titles_html = soup.find_all('h3')
# book_titles = [i.a['title'] for i in titles_html]

# csv_file = 'books.csv'
# headers = ['title', 'price']
# combined_data = list(zip(book_titles, cleaned_prices))

# with open(csv_file, 'a', newline='', encoding='utf-8') as file:
#     writer = csv.writer(file)
#     writer.writerow(headers)
#     writer.writerows(combined_data)
    
# for page in range(2, 51):
#     print(f'Scraping page {page}...')
#     content = requests.get(f'https://books.toscrape.com/catalogue/page-{page}.html')    
#     content.encoding = 'utf-8'
#     soup = BeautifulSoup(content.text, 'html.parser')

#     prices_html = soup.find_all('p', class_='price_color')
#     cleaned_prices = [float(i.text.strip('£')) for i in prices_html]

#     titles_html = soup.find_all('h3')
#     book_titles = [i.a['title'] for i in titles_html]

#     csv_file = 'books.csv'
#     combined_data = list(zip(book_titles, cleaned_prices))

#     with open(csv_file, 'a', newline='', encoding='utf-8') as file:
#         writer = csv.writer(file)
#         writer.writerows(combined_data)
        
data = pd.read_csv('books.csv')
data.to_excel('books_data.xlsx')