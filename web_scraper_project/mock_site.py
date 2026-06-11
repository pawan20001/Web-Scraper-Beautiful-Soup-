"""
mock_site.py
------------
Generates realistic fake HTML pages that simulate a bookstore website.
The scraper will parse these instead of hitting the real internet,
so this project works 100% offline.
"""

# ──────────────────────────────────────────────
#  MOCK HTML – Bookstore listing page (page 1)
# ──────────────────────────────────────────────
PAGE_1 = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>BookHaven – Page 1</title></head>
<body>
  <header>
    <h1 class="site-title">BookHaven Online Store</h1>
    <p class="tagline">Your favourite books at the best prices</p>
  </header>

  <nav class="breadcrumb">
    <a href="/">Home</a> &rsaquo; <a href="/catalogue/">All Books</a>
  </nav>

  <section id="catalogue">
    <p class="result-count">Showing 1–5 of 10 results</p>

    <article class="book-card" data-book-id="1">
      <a href="/catalogue/a-light-in-the-attic/">
        <img src="/media/a-light-in-the-attic.jpg" alt="A Light in the Attic">
        <h3 class="book-title">A Light in the Attic</h3>
      </a>
      <p class="price">£51.77</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="3">★★★☆☆</span>
      <p class="genre">Poetry</p>
    </article>

    <article class="book-card" data-book-id="2">
      <a href="/catalogue/tipping-the-velvet/">
        <img src="/media/tipping-the-velvet.jpg" alt="Tipping the Velvet">
        <h3 class="book-title">Tipping the Velvet</h3>
      </a>
      <p class="price">£53.74</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="1">★☆☆☆☆</span>
      <p class="genre">Historical Fiction</p>
    </article>

    <article class="book-card" data-book-id="3">
      <a href="/catalogue/soumission/">
        <img src="/media/soumission.jpg" alt="Soumission">
        <h3 class="book-title">Soumission</h3>
      </a>
      <p class="price">£50.10</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="1">★☆☆☆☆</span>
      <p class="genre">Fiction</p>
    </article>

    <article class="book-card" data-book-id="4">
      <a href="/catalogue/sharp-objects/">
        <img src="/media/sharp-objects.jpg" alt="Sharp Objects">
        <h3 class="book-title">Sharp Objects</h3>
      </a>
      <p class="price">£47.82</p>
      <p class="availability out-of-stock">Out of stock</p>
      <span class="star-rating" data-rating="4">★★★★☆</span>
      <p class="genre">Mystery</p>
    </article>

    <article class="book-card" data-book-id="5">
      <a href="/catalogue/sapiens/">
        <img src="/media/sapiens.jpg" alt="Sapiens">
        <h3 class="book-title">Sapiens: A Brief History of Humankind</h3>
      </a>
      <p class="price">£54.23</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="5">★★★★★</span>
      <p class="genre">History</p>
    </article>
  </section>

  <div class="pagination">
    <a href="/catalogue/page-2.html" class="next">next</a>
  </div>
</body>
</html>"""

# ──────────────────────────────────────────────
#  MOCK HTML – Bookstore listing page (page 2)
# ──────────────────────────────────────────────
PAGE_2 = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>BookHaven – Page 2</title></head>
<body>
  <header>
    <h1 class="site-title">BookHaven Online Store</h1>
  </header>

  <section id="catalogue">
    <p class="result-count">Showing 6–10 of 10 results</p>

    <article class="book-card" data-book-id="6">
      <a href="/catalogue/the-power-of-now/">
        <h3 class="book-title">The Power of Now</h3>
      </a>
      <p class="price">£37.59</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="5">★★★★★</span>
      <p class="genre">Self Help</p>
    </article>

    <article class="book-card" data-book-id="7">
      <a href="/catalogue/meditations/">
        <h3 class="book-title">Meditations</h3>
      </a>
      <p class="price">£25.89</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="5">★★★★★</span>
      <p class="genre">Philosophy</p>
    </article>

    <article class="book-card" data-book-id="8">
      <a href="/catalogue/the-great-gatsby/">
        <h3 class="book-title">The Great Gatsby</h3>
      </a>
      <p class="price">£12.99</p>
      <p class="availability out-of-stock">Out of stock</p>
      <span class="star-rating" data-rating="3">★★★☆☆</span>
      <p class="genre">Classic Fiction</p>
    </article>

    <article class="book-card" data-book-id="9">
      <a href="/catalogue/atomic-habits/">
        <h3 class="book-title">Atomic Habits</h3>
      </a>
      <p class="price">£14.99</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="5">★★★★★</span>
      <p class="genre">Self Help</p>
    </article>

    <article class="book-card" data-book-id="10">
      <a href="/catalogue/1984/">
        <h3 class="book-title">1984</h3>
      </a>
      <p class="price">£9.99</p>
      <p class="availability in-stock">In stock</p>
      <span class="star-rating" data-rating="5">★★★★★</span>
      <p class="genre">Dystopian Fiction</p>
    </article>
  </section>

  <div class="pagination">
    <a href="/catalogue/page-1.html" class="previous">previous</a>
  </div>
</body>
</html>"""

PAGES = [PAGE_1, PAGE_2]
