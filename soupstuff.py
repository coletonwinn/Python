import requests
import pandas
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class Book:

    def __init__(
        self,
        title,
        price,
        rating,
        availability,
        category,
        url
    ):

        self.title = title
        self.price = price
        self.rating = rating
        self.availability = availability
        self.category = category
        self.url = url




#request site and error out if not available
home_url = "https://books.toscrape.com/index.html"
response = requests.get(home_url, timeout=10)
response.raise_for_status()


#Convert html into a searchable Beautifulsoup object
soup = BeautifulSoup(response.text, "html.parser")


# empty list to eventually store books in
books = []

#find all the books on the current page
book_cards = soup.select("article.product_pod")

#go through each card in the list
for card in book_cards:

    #find title
    title_link = card.select_one("h3 a")
    title = title_link["title"]

    price_text = card.select_one("p.price_color").get_text(strip=True)

    print(price_text)