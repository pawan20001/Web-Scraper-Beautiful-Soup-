"""
scraper.py
----------
Web Scraper using BeautifulSoup — Beginner-Friendly Version
============================================================

WHAT THIS FILE DOES:
  Defines all the reusable scraping functions.
  Each function does ONE clear job and is heavily commented
  so you can understand exactly what's happening.

KEY CONCEPTS COVERED:
  1. Parsing HTML with BeautifulSoup
  2. Finding elements by tag, class, id, attribute
  3. Extracting text, attributes, and links
  4. Navigating the DOM tree (parent, children, siblings)
  5. Cleaning / transforming scraped data
  6. Multi-page scraping (following pagination)
"""

# ── IMPORTS ──────────────────────────────────────────────────────────────────
import re                          # Regular expressions (for cleaning text)
import time                        # For adding delays between requests
from bs4 import BeautifulSoup      # The main HTML parser
# requests is imported but swapped for mock data in this offline project


# ── SECTION 1: PARSING BASICS ────────────────────────────────────────────────

def parse_html(html_string):
    """
    Turn a raw HTML string into a BeautifulSoup object.

    BeautifulSoup needs two things:
      1. The HTML content (a string)
      2. A parser — we use 'lxml' (fast C-based parser)
         Other options: 'html.parser' (built-in, slower), 'html5lib'

    Returns a BeautifulSoup object you can query like a DOM tree.
    """
    soup = BeautifulSoup(html_string, 'lxml')
    return soup


def demo_basic_selectors(soup):
    """
    Demonstrates the most common ways to find elements.
    Think of these as your scraping toolkit.
    """
    print("\n" + "="*50)
    print("  DEMO: Basic BeautifulSoup Selectors")
    print("="*50)

    # ── find() — returns the FIRST matching element ──
    first_title = soup.find('h3', class_='book-title')
    print(f"\n[find()] First book title tag : {first_title}")
    print(f"[.text]  Its text content     : {first_title.text.strip()}")

    # ── find_all() — returns ALL matching elements as a list ──
    all_prices = soup.find_all('p', class_='price')
    print(f"\n[find_all()] Number of prices found : {len(all_prices)}")
    print(f"[find_all()] First 3 price texts    : {[p.text.strip() for p in all_prices[:3]]}")

    # ── CSS selector with select() — most flexible ──
    # Works just like CSS: tag, .class, #id, [attribute]
    in_stock = soup.select('p.availability.in-stock')
    print(f"\n[select()] In-stock items : {len(in_stock)}")

    # ── Get an attribute value ──
    first_card = soup.find('article', class_='book-card')
    book_id = first_card.get('data-book-id')          # .get() is safe (no KeyError)
    print(f"\n[.get()]  First card's data-book-id : {book_id}")

    # ── Navigate the tree: parent, children, next_sibling ──
    title_tag   = soup.find('h3', class_='book-title')
    parent_link = title_tag.parent                     # <a href="..."> wrapping the h3
    print(f"\n[.parent]        Parent tag name  : {parent_link.name}")
    print(f"[.parent .get()]  href attribute  : {parent_link.get('href')}")


# ── SECTION 2: EXTRACTING ONE BOOK ───────────────────────────────────────────

def extract_book(card):
    """
    Given a single <article class="book-card"> element,
    extract all fields and return them as a clean dictionary.

    This is the core extraction function — understand this
    and you can scrape almost any structured site.

    Args:
        card: A BeautifulSoup Tag object for one book card.

    Returns:
        dict with keys: id, title, price, price_float,
                        availability, rating, genre, url
    """

    # ── Title ──
    # find() returns None if not found, so we use 'or' as a fallback
    title_tag = card.find('h3', class_='book-title')
    title     = title_tag.text.strip() if title_tag else 'Unknown Title'

    # ── Price ──
    # Raw text looks like "£51.77" — we clean it to get a float too
    price_tag  = card.find('p', class_='price')
    price_raw  = price_tag.text.strip() if price_tag else '£0.00'
    price_float = clean_price(price_raw)              # e.g. 51.77

    # ── Availability ──
    avail_tag    = card.find('p', class_='availability')
    availability = avail_tag.text.strip() if avail_tag else 'Unknown'
    in_stock     = 'in-stock' in avail_tag.get('class', []) if avail_tag else False

    # ── Star Rating ──
    # The rating value is stored in a data attribute: data-rating="3"
    rating_tag = card.find('span', class_='star-rating')
    rating     = int(rating_tag.get('data-rating', 0)) if rating_tag else 0

    # ── Genre ──
    genre_tag = card.find('p', class_='genre')
    genre     = genre_tag.text.strip() if genre_tag else 'Unknown'

    # ── URL ──
    # The link wraps the title; grab its href attribute
    link_tag = card.find('a', href=True)
    url      = link_tag.get('href', '#') if link_tag else '#'

    # ── Book ID from data attribute ──
    book_id = int(card.get('data-book-id', 0))

    return {
        'id'          : book_id,
        'title'       : title,
        'price'       : price_raw,        # e.g. "£51.77"
        'price_float' : price_float,      # e.g. 51.77
        'availability': availability,
        'in_stock'    : in_stock,
        'rating'      : rating,           # integer 1–5
        'genre'       : genre,
        'url'         : url,
    }


def clean_price(price_str):
    """
    Convert a price string like '£51.77' or '$9.99' into a float.

    We use a regular expression to pull out just the digits and dot.
    re.search(pattern, string) looks for the pattern anywhere in the string.
    \\d+ means "one or more digits"
    \\.?  means "optional dot"
    """
    match = re.search(r'[\d]+\.?[\d]*', price_str)
    if match:
        return float(match.group())
    return 0.0


# ── SECTION 3: SCRAPING A FULL PAGE ──────────────────────────────────────────

def scrape_page(html_string):
    """
    Parse one full page of book listings.

    Steps:
      1. Parse HTML → BeautifulSoup
      2. Find ALL book cards on the page
      3. Extract each card into a dict
      4. Check if there's a 'next page' link

    Returns:
        tuple: (list of book dicts, next_page_url or None)
    """
    soup  = parse_html(html_string)
    books = []

    # find_all() returns a list of all matching tags
    cards = soup.find_all('article', class_='book-card')
    print(f"  Found {len(cards)} book cards on this page.")

    for card in cards:
        book = extract_book(card)
        books.append(book)

    # Check for pagination — look for <a class="next">
    next_link = soup.select_one('div.pagination a.next')
    next_url  = next_link.get('href') if next_link else None

    return books, next_url


# ── SECTION 4: MULTI-PAGE SCRAPER ────────────────────────────────────────────

def scrape_all_pages(pages, delay=0.5):
    """
    Scrape multiple pages, following pagination automatically.

    In a real project, 'pages' would be fetched with requests.get(url).
    Here we pass in pre-loaded HTML strings (offline mode).

    Args:
        pages  : list of HTML strings (one per page)
        delay  : seconds to wait between pages (polite scraping)

    Returns:
        list of all book dicts across all pages
    """
    all_books  = []
    page_num   = 1

    for html in pages:
        print(f"\n--- Scraping page {page_num} ---")
        books, next_url = scrape_page(html)
        all_books.extend(books)

        if next_url:
            print(f"  Next page link found: {next_url}")
            print(f"  Waiting {delay}s before next request (polite scraping)...")
            time.sleep(delay)   # Always add delays — don't hammer real servers!
        else:
            print("  No more pages.")

        page_num += 1

    return all_books


# ── SECTION 5: DATA ANALYSIS HELPERS ─────────────────────────────────────────

def filter_books(books, min_rating=None, max_price=None, genre=None, in_stock_only=False):
    """
    Filter the scraped book list by various criteria.

    This is pure Python list comprehension — nothing BeautifulSoup-specific.
    But it shows how to work with your scraped data once you have it.

    Args:
        books        : list of book dicts from scrape_all_pages()
        min_rating   : keep only books with rating >= this value
        max_price    : keep only books with price <= this value
        genre        : keep only books matching this genre (case-insensitive)
        in_stock_only: if True, keep only in-stock books

    Returns:
        filtered list of book dicts
    """
    result = books

    if min_rating is not None:
        result = [b for b in result if b['rating'] >= min_rating]

    if max_price is not None:
        result = [b for b in result if b['price_float'] <= max_price]

    if genre is not None:
        result = [b for b in result if b['genre'].lower() == genre.lower()]

    if in_stock_only:
        result = [b for b in result if b['in_stock']]

    return result


def sort_books(books, by='price_float', reverse=False):
    """
    Sort books by any field.

    sorted() with key=lambda keeps the original list intact
    and returns a new sorted list.
    """
    return sorted(books, key=lambda b: b[by], reverse=reverse)


def summarize(books):
    """
    Print a summary report of the scraped data.
    """
    if not books:
        print("No books to summarize.")
        return

    prices  = [b['price_float'] for b in books]
    ratings = [b['rating']      for b in books]

    in_stock_count = sum(1 for b in books if b['in_stock'])
    genres         = {}
    for b in books:
        genres[b['genre']] = genres.get(b['genre'], 0) + 1

    print("\n" + "="*50)
    print("  SCRAPE SUMMARY")
    print("="*50)
    print(f"  Total books scraped : {len(books)}")
    print(f"  In stock            : {in_stock_count} / {len(books)}")
    print(f"  Price range         : £{min(prices):.2f} – £{max(prices):.2f}")
    print(f"  Average price       : £{sum(prices)/len(prices):.2f}")
    print(f"  Average rating      : {sum(ratings)/len(ratings):.1f} / 5")
    print(f"\n  Books by genre:")
    for genre, count in sorted(genres.items(), key=lambda x: -x[1]):
        print(f"    {genre:<25} {count} book(s)")
