# BookHaven Web Scraper
### A Beginner's BeautifulSoup Project

---

## What This Project Does

Scrapes a **bookstore website** (simulated offline) and extracts:
- Book titles
- Prices (raw string + float for math)
- Availability (in stock / out of stock)
- Star ratings (1–5)
- Genre
- Page URL

Then **filters, sorts, summarises**, and **exports** the data to CSV and JSON.

---

## How to Run

```bash
# 1. Install dependencies (once)
pip install beautifulsoup4 requests lxml

# 2. Run the project
python main.py

# 3. Check outputs
ls output/
```

---

## File Structure

```
web_scraper_project/
│
├── main.py          ← Run this! Orchestrates all steps
├── scraper.py       ← All BeautifulSoup logic (heavily commented)
├── exporter.py      ← Save data to CSV / JSON / terminal table
├── mock_site.py     ← Fake HTML pages (offline demo)
├── README.md        ← This file
│
└── output/          ← Generated when you run main.py
    ├── books.csv
    ├── books.json
    └── top_rated_books.csv
```

---

## BeautifulSoup Cheat Sheet

### Setup
```python
from bs4 import BeautifulSoup
soup = BeautifulSoup(html_string, 'lxml')
```

### Finding Elements

| Method | What it does | Example |
|--------|-------------|---------|
| `find(tag)` | First match | `soup.find('h1')` |
| `find(tag, class_=)` | First match by class | `soup.find('p', class_='price')` |
| `find_all(tag)` | All matches (list) | `soup.find_all('div')` |
| `select(css)` | CSS selector (list) | `soup.select('article.book-card')` |
| `select_one(css)` | CSS selector, first | `soup.select_one('.next')` |

### Getting Data Out

```python
tag.text              # All text inside the tag (including children)
tag.get_text(strip=True)  # Text, with whitespace stripped
tag.get('href')       # Safe attribute access (no KeyError)
tag['href']           # Direct attribute access (raises KeyError if missing)
tag.name              # The tag name, e.g. 'a', 'div', 'p'
```

### Navigating the Tree

```python
tag.parent            # The element containing this tag
tag.children          # Direct children (iterator)
tag.find('span')      # Search inside this tag only
tag.next_sibling      # Next element at the same level
```

### Searching by Attribute

```python
# Any attribute
soup.find('span', attrs={'data-rating': '5'})

# Multiple classes
soup.find('p', class_=['availability', 'in-stock'])

# Partial text match with regex
import re
soup.find_all('p', string=re.compile('stock'))
```

---

## Using with Real Websites

Replace the mock HTML with real HTTP requests:

```python
import requests
from bs4 import BeautifulSoup

# 1. Fetch the page
url      = 'https://books.toscrape.com'
response = requests.get(url, timeout=10)
response.raise_for_status()   # Raises an error for 4xx / 5xx status codes

# 2. Parse it
soup = BeautifulSoup(response.text, 'lxml')

# 3. Now use all the same find / select methods as normal
titles = soup.find_all('h3')
```

**Always add a delay between requests** so you don't overload the server:
```python
import time
time.sleep(1)   # Wait 1 second between requests
```

---

## Key Concepts Covered

1. **Parsing HTML** — `BeautifulSoup(html, 'lxml')`
2. **Finding by tag** — `find()`, `find_all()`
3. **Finding by class** — `class_='...'` keyword
4. **CSS selectors** — `select()`, `select_one()`
5. **Getting text** — `.text`, `.get_text()`
6. **Getting attributes** — `.get('href')`, `['src']`
7. **Data attributes** — `data-rating`, `data-book-id`
8. **DOM traversal** — `.parent`, `.children`, `.find()` on a tag
9. **Cleaning data** — regex, `.strip()`, type conversion
10. **Pagination** — following 'next page' links
11. **Filtering & sorting** — pure Python list operations
12. **Exporting** — `csv.DictWriter`, `json.dump`
