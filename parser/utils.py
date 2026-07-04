import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

ua = UserAgent()

def get_soup(url):
    headers = {"User-Agent": ua.random}
    response = requests.get(url, headers=headers)
    return BeautifulSoup(response.text, "html.parser")