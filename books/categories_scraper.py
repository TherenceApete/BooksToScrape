from books import scrapper
from bs4 import BeautifulSoup
from books import util

def scrap_to_get_categories():
    response = scrapper.make_request_to_homepage()
    soup = BeautifulSoup(response.content, "lxml")
    categories = soup.find("ul", class_="nav nav-list").li.ul.find_all("a")

    category_dictionary = {}
    for category in categories:
        category_name = category.text.strip().lower()
        category_link = category["href"].replace("catalogue/", "")
        category_dictionary[category_name] = category_link
    return category_dictionary


def get_url_path_for_category_request(args, session):
    try:
        categories = scrap_to_get_categories()
        category_key = args.category.lower()
        category_uri = categories.get(category_key)
        if not category_uri:
            print(f"Category '{category_key}' not found.")
            return None
        response = scrapper.make_request(session=session, url_path=category_uri.strip(".html"))
        if util.check_if_next_page_exist(response.content):
            url_path = category_uri.strip("index.html") + "page-"
        else:
            url_path = categories[category_key].strip(".html")
        return url_path
    except KeyError as e:
        print(f"The category does not exist {e}")
        return None







