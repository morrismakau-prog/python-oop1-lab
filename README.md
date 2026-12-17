# Bookstore: Book and Coffee

Two small Python classes that model things a bookstore carries: a `Book`
that can be read online one page at a time, and a `Coffee` from the store's
cafe that can be tipped on.

## Features

- `Book`: a title, a page count that must be a whole number, and `turn_page()`.
- `Coffee`: a size that must be Small, Medium or Large, a price, and `tip()`,
  which says thanks and adds 1 to the price.
- Invalid values never crash the program. A friendly message is printed and
  the old value is kept.

## Installation

```bash
git clone https://github.com/morrismakau-prog/python-oop1-lab.git
cd python-oop1-lab
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install pytest
```

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("And Then There Were None", 272)
book.turn_page()            # Flipping the page...wow, you read fast!
book.page_count = "lots"    # page_count must be an integer (value stays 272)

latte = Coffee("Large", 2.50)
latte.tip()                 # This coffee is great, here's a tip!
latte.price                 # 3.5
latte.size = "Huge"         # size must be Small, Medium, or Large
```

## Design

| Class | Attributes | Methods |
|---|---|---|
| `Book` | `title`, `page_count` (integer only) | `turn_page()` |
| `Coffee` | `size` (Small, Medium or Large only), `price` | `tip()` |

`page_count` and `size` are properties. Their setters check every new value,
including the one passed to `__init__`.

## Running the tests

```bash
python -m pytest
```

![All tests passing](docs/screenshot.png)

## Project structure

```
lib/book.py                 Book class
lib/coffee.py               Coffee class
lib/testing/book_test.py    Book tests
lib/testing/coffee_test.py  Coffee tests
pytest.ini                  puts the project root and lib/ on the import path
```
