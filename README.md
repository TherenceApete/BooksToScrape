# 📚 Books to Scrape CLI

A Python-based command-line application that scrapes book data (title, price, availability, rating, and URL) from [books.toscrape.com](https://books.toscrape.com), an open website for practicing web scraping.

## 🚀 Features

- Scrape all books or by specific category
- Automatically handles pagination
- Saves results to a structured CSV file
- Graceful error handling and clean CLI output

---

## 🧰 Technologies Used

- Python 3.10+
- `requests`
- `BeautifulSoup (bs4)`
- `argparse`
- `csv`

---

## 🛠️ Project Structure
books_scraper/
├── books/
│ ├── scraper.py # Core scraping logic
│ ├── categories.py # Fetch available book categories
│ ├── writer.py # Write data to CSV
│
├── cli.py # Command-line interface (entry point)
├── requirements.txt # List of dependencies
└── README.md # You're here