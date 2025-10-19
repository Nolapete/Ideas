from celery import shared_task
from .scraper import scrape_clownfish_genetics

@shared_task
def start_scraping_task(url):
    scrape_clownfish_genetics(url)
    return f"Scraping task for {url} completed."
