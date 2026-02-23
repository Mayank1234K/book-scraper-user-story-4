import logging

# Configure logging
logging.basicConfig(
    filename='book_scraper.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def get_logger():
    return logging.getLogger()