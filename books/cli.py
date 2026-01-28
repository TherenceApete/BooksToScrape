import argparse
import requests
from books import scrapper
from books import exporter
from books import categories_scraper
from books import util

book_list = []

def main():
    page = 1
    url_path = "page-"
    parser = argparse.ArgumentParser(description="Run the script with optional arguments.")
    parser.add_argument('--category', type=str, help='Specify a category (e.g., for example)')
    args = parser.parse_args()
    keep_going = True

    with requests.Session() as session:
        if args.category:
            url_path = categories_scraper.get_url_path_for_category_request(args, session)
            if not url_path:
                print("Cannot proceed without a valid URL path")
                return
        while keep_going:
            if "page" not in url_path:
                response = scrapper.make_request(session=session, url_path=url_path)
                keep_going = False
            else:
                response = scrapper.make_request(session=session, url_path=url_path + str(page))
            if not response:
                break
            books = scrapper.parse_books_on_page(response.content, page)
            book_list.extend(books)
            if util.check_if_next_page_exist(response.content):
                page += 1
            else:
                keep_going = False
        exporter.write_to_csv(book_list, args.category)
        csv_filename = f"{args.category}_books.csv" if args.category else "books.csv"
        print(f"✅ Scraping complete. {len(book_list)} books saved to {csv_filename}.")

if __name__ == "__main__":
    main()
