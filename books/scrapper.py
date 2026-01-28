import  requests

from bs4 import BeautifulSoup

base_path = "https://books.toscrape.com/catalogue/"



def make_request(session=None, url_path=None):
    try:
        response = session.get(f"{base_path}{url_path}.html", timeout=1)
        response.raise_for_status()
        return response
    except requests.exceptions.HTTPError as err:
        print(f"An error occurred {err}")
        return None
    except requests.exceptions.ConnectionError as err:
        print(f"Error when connecting {err}")
        return None
    except requests.exceptions.Timeout as err:
        print(f"The request timed out {err}")
        return None
    except requests.exceptions.RequestException as err:
        print(f"An error occurred during the request {err}")
        return None


def make_request_to_homepage():
    try:
        response = requests.get("https://books.toscrape.com", timeout=1)
        response.raise_for_status()
        return response
    except requests.exceptions.HTTPError as err:
        print(f"An error occurred {err}")
        return None
    except requests.exceptions.ConnectionError as err:
        print(f"Error when connecting {err}")
        return None
    except requests.exceptions.Timeout as err:
        print(f"The request timed out {err}")
        return None
    except requests.exceptions.RequestException as err:
        print(f"An error occurred during the request {err}")
        return None

def parse_books_on_page(content, page):

    try:
        soup = BeautifulSoup(content, "lxml")
        books = soup.select("article.product_pod")
        books_on_page = []
        for book in books:
            book_url = base_path + book.select_one(".image_container a")["href"].replace("../../../", "")
            book_price = float(book.select_one(".price_color").getText(strip=True).replace("£", ""))
            availability = book.select_one(".instock.availability").getText(strip=True)
            book_stars = book.p["class"][-1]
            book_title = book.h3.a["title"]
            books_on_page.append([book_title, book_price, availability, book_stars, book_url])
        print(f"Page {page} done")
        return books_on_page
    except (AttributeError, TypeError, ValueError, KeyError) as err:
        print(f"⚠️Skipped a book on page {page} due to parsing error: {err}")
        return []