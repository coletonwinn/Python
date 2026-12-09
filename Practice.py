import requests
import pandas
import bs4

url = "https://books.toscrape.com/index.html"

response = requests.get(url, timeout=10)
response.raise_for_status()
