import requests
import csv
from bs4 import BeautifulSoup
from scraper.extractor import extract_book_data
from scraper.logger import get_logger

BASE_URL = "http://books.toscrape.com/catalogue/"
START_URL = "http://books.toscrape.com/"

logger = get_logger()

def scrape_books():
    """
    Main function to scrape all pages
    """

    books = []
    page_url = START_URL

    while page_url:
        try:
            response = requests.get(page_url, timeout=10)

            # Handle HTTP errors
            if response.status_code != 200:
                logger.error(f"HTTP Error {response.status_code} at {page_url}")
                break

            soup = BeautifulSoup(response.text, 'html.parser')

            book_list = soup.find_all('article', class_='product_pod')

            for book in book_list:
                data = extract_book_data(book, BASE_URL)
                if data:
                    books.append(data)

            # Pagination
            next_button = soup.find('li', class_='next')
            if next_button:
                next_page = next_button.a['href']
                page_url = START_URL + next_page
            else:
                page_url = None

        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            break

    save_to_csv(books)


def save_to_csv(books):
    """
    Save scraped data into CSV file
    """

    keys = ["Title", "Price", "Rating", "Availability", "URL"]

    with open("books_data.csv", "w", newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(books)

    logger.info("Data saved to books_data.csv")


if __name__ == "__main__":
    scrape_books()