from bs4 import BeautifulSoup
import logging

logger = logging.getLogger()

def extract_book_data(book, base_url):
    """
    Extracts title, price, rating, availability, and URL
    from a single book HTML block.
    """

    try:
        # Title
        title = book.h3.a['title']

        # Price
        price = book.find('p', class_='price_color').text.strip()

        # Rating (convert star class to number)
        rating_class = book.find('p', class_='star-rating')['class'][1]
        rating_map = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5
        }
        rating = rating_map.get(rating_class, 0)

        # Availability
        availability = book.find('p', class_='instock availability').text.strip()

        # Product URL
        relative_url = book.h3.a['href']
        url = base_url + relative_url.replace('../../../', '')

        return {
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "URL": url
        }

    except Exception as e:
        logger.error(f"Missing field in book: {e}")
        return None