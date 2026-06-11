"""
exporter.py
-----------
Save scraped data to CSV and JSON files.

WHY EXPORT?
  Scraped data is only useful if you can store and reuse it.
  CSV works great for spreadsheets (Excel, Google Sheets).
  JSON works great for APIs and further processing.
"""

import csv
import json
import os
from datetime import datetime


def save_to_csv(books, filename='books.csv'):
    """
    Write a list of book dicts to a CSV file.

    csv.DictWriter automatically uses the dict keys as column headers.
    extrasaction='ignore' means extra keys in dicts won't cause errors.
    """
    if not books:
        print("  No books to save.")
        return

    # Use the keys from the first book as CSV column headers
    fieldnames = list(books[0].keys())

    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()           # Write the header row
        writer.writerows(books)        # Write all data rows

    print(f"  ✓ Saved {len(books)} books to '{filename}'")


def save_to_json(books, filename='books.json'):
    """
    Write a list of book dicts to a JSON file.

    indent=2 makes the JSON human-readable (pretty-printed).
    ensure_ascii=False preserves special characters like £.
    """
    output = {
        'scraped_at'  : datetime.now().isoformat(),
        'total_books' : len(books),
        'books'       : books
    }

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"  ✓ Saved {len(books)} books to '{filename}'")


def print_table(books, max_rows=None):
    """
    Print books as a formatted table to the terminal.
    Useful for quick inspection of scraped data.
    """
    if not books:
        print("  No books to display.")
        return

    display = books[:max_rows] if max_rows else books

    # Column widths
    w_id    = 3
    w_title = 40
    w_price = 8
    w_stock = 11
    w_stars = 7
    w_genre = 20

    # Header
    header = (
        f"{'ID':>{w_id}}  "
        f"{'Title':<{w_title}}  "
        f"{'Price':>{w_price}}  "
        f"{'Stock':<{w_stock}}  "
        f"{'Rating':<{w_stars}}  "
        f"{'Genre':<{w_genre}}"
    )
    print("\n" + "-" * len(header))
    print(header)
    print("-" * len(header))

    for b in display:
        stars = '★' * b['rating'] + '☆' * (5 - b['rating'])
        title = b['title'][:w_title-1] + '…' if len(b['title']) > w_title else b['title']
        stock = '✓ In stock' if b['in_stock'] else '✗ Out of stock'
        print(
            f"{b['id']:>{w_id}}  "
            f"{title:<{w_title}}  "
            f"{b['price']:>{w_price}}  "
            f"{stock:<{w_stock}}  "
            f"{stars:<{w_stars}}  "
            f"{b['genre']:<{w_genre}}"
        )

    print("-" * len(header))
    if max_rows and len(books) > max_rows:
        print(f"  ... and {len(books) - max_rows} more rows")
