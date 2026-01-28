from bs4 import BeautifulSoup

def check_if_next_page_exist(content):
    soup = BeautifulSoup(content, "lxml")
    return bool(soup.select("li.next > a"))