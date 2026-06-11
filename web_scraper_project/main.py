"""
main.py
-------
BookHaven Scraper — Main Runner
================================

PROJECT: Scrape a bookstore website, extract book data,
         filter & sort it, then save to CSV and JSON.

HOW TO RUN:
    python main.py

WHAT IT DOES (step by step):
    1. Load mock HTML pages (simulates fetching real web pages)
    2. Parse HTML with BeautifulSoup
    3. Extract: title, price, availability, rating, genre
    4. Filter: only 5-star books; books under £50; in-stock only
    5. Sort: by price (cheapest first)
    6. Export: CSV + JSON files
    7. Print: summary stats + formatted table

FILE STRUCTURE:
    main.py         ← you are here (run this)
    scraper.py      ← all BeautifulSoup scraping logic
    exporter.py     ← CSV / JSON / table output
    mock_site.py    ← fake HTML pages (offline demo data)
    output/
      books.csv     ← generated after running
      books.json    ← generated after running

REAL-WORLD USAGE (replace mock with requests):
    import requests
    response = requests.get('https://books.toscrape.com', timeout=10)
    response.raise_for_status()
    html = response.text
    # Then pass html into scrape_page() as normal
"""

import os
import sys

# ── Import our modules ────────────────────────────────────────────────────────
from mock_site import PAGES               # Our fake HTML pages
from scraper   import (
    parse_html,
    demo_basic_selectors,
    scrape_all_pages,
    filter_books,
    sort_books,
    summarize,
)
from exporter  import save_to_csv, save_to_json, print_table


# ── Output directory ──────────────────────────────────────────────────────────
OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ─────────────────────────────────────────────────────────────────────────────
def main():
    print("\n" + "█"*55)
    print("  BookHaven Web Scraper — BeautifulSoup Project")
    print("█"*55)

    # ─────────────────────────────────────────────────────
    # STEP 1 — Show how BeautifulSoup selectors work
    # This is purely educational: parse page 1 and demo
    # the most important BeautifulSoup methods.
    # ─────────────────────────────────────────────────────
    print("\n\n⬡ STEP 1: BeautifulSoup Selector Demo")
    soup = parse_html(PAGES[0])           # Parse page 1 HTML
    demo_basic_selectors(soup)            # Show find / find_all / select / .text / .get


    # ─────────────────────────────────────────────────────
    # STEP 2 — Scrape all pages
    # scrape_all_pages() loops through every page,
    # extracts all book cards, and returns a flat list.
    # ─────────────────────────────────────────────────────
    print("\n\n⬡ STEP 2: Scraping All Pages")
    all_books = scrape_all_pages(PAGES, delay=0.1)
    print(f"\n  Total books collected: {len(all_books)}")


    # ─────────────────────────────────────────────────────
    # STEP 3 — Print full results table
    # ─────────────────────────────────────────────────────
    print("\n\n⬡ STEP 3: All Scraped Books")
    print_table(all_books)


    # ─────────────────────────────────────────────────────
    # STEP 4 — Filter & Sort
    # Demonstrate how to slice and dice scraped data.
    # ─────────────────────────────────────────────────────
    print("\n\n⬡ STEP 4: Filtering & Sorting")

    # Filter 1: Only 5-star books
    top_rated = filter_books(all_books, min_rating=5)
    print(f"\n  5-star books ({len(top_rated)} found):")
    print_table(top_rated)

    # Filter 2: In-stock books under £40
    affordable_instock = filter_books(all_books, max_price=40.0, in_stock_only=True)
    print(f"\n  In-stock books under £40 ({len(affordable_instock)} found):")
    print_table(affordable_instock)

    # Sort all books by price (cheapest first)
    sorted_by_price = sort_books(all_books, by='price_float', reverse=False)
    print(f"\n  All books sorted cheapest → most expensive:")
    print_table(sorted_by_price)

    # Sort all books by rating (highest first)
    sorted_by_rating = sort_books(all_books, by='rating', reverse=True)
    print(f"\n  All books sorted by rating (best first):")
    print_table(sorted_by_rating)


    # ─────────────────────────────────────────────────────
    # STEP 5 — Summary stats
    # ─────────────────────────────────────────────────────
    print("\n\n⬡ STEP 5: Summary Statistics")
    summarize(all_books)


    # ─────────────────────────────────────────────────────
    # STEP 6 — Export
    # Save everything to CSV and JSON.
    # ─────────────────────────────────────────────────────
    print("\n\n⬡ STEP 6: Exporting Data")
    save_to_csv(all_books,  filename=os.path.join(OUTPUT_DIR, 'books.csv'))
    save_to_json(all_books, filename=os.path.join(OUTPUT_DIR, 'books.json'))

    # Also export just the top-rated books
    save_to_csv(top_rated,  filename=os.path.join(OUTPUT_DIR, 'top_rated_books.csv'))

    print(f"\n  All files saved to: ./{OUTPUT_DIR}/")


    # ─────────────────────────────────────────────────────
    # DONE
    # ─────────────────────────────────────────────────────
    print("\n\n" + "█"*55)
    print("  Scraping complete!")
    print("  Check the output/ folder for CSV and JSON files.")
    print("█"*55 + "\n")


if __name__ == '__main__':
    main()
