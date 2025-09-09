"""@@@TODO."""

from bs4 import BeautifulSoup
import requests


# function to extract html document from given url
def getHTMLdocument(url):
    # request for HTML document of given url
    response = requests.get(url)

    # response will be provided in JSON format
    return response.text


def download(html):
    """@@@TODO. I'm a docstring."""
    soup = BeautifulSoup(html, 'html.parser')
    return [tag.text for tag in soup.find_all('b') if len(tag.find_all()) == 0][1:]
    ...
