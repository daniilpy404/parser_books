import time
import random
from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

from fake_useragent import UserAgent
from config import BASE_URL
from db import insert_book, init_db
from parser.utils import get_soup

ua = UserAgent()

def parse_book(url):
    soup = get_soup(url)

    title = soup.find("h1").text.strip()
    price = soup.find("p", class_="price_color").text.strip()
    genre = soup.select("ul.breadcrumb li a")[2].text.strip()

    return title, genre, price, url

def parse_page(url):
    soup = get_soup(url)
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        link = book.find("a")["href"]
        book_url = urljoin(url, link)

        data = parse_book(book_url)
        insert_book(data)

        time.sleep(random.uniform(2, 5))

    next_btn = soup.find("li", class_="next")
    if next_btn:
        next_page = next_btn.find("a")["href"]
        return urljoin(url, next_page)
    return None

def run_parser():
    init_db()
    url = BASE_URL

    while url:
        url = parse_page(url)