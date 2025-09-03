# Book Catalog CLI

A small command-line app to manage a personal book catalog:
add/search/list/delete books and add 1–10 ratings. Data is persisted to a local JSON file so it survives restarts.

## Features

- List all books with average rating
- Case-insensitive search by title/author
- Add a new book (with duplicate check)
- Add a rating (validated: integer 1–10)
- Delete a book (with confirmation)
- JSON persistence (`book_app/catalog.json`)

## Tech

- Python 3.11+
- Standard library only (`json`, `os`) — no external deps

## Project Structure
book_app/ # project root
├─ book_app/ # package
│ ├─ init.py
│ └─ book_catalog.py # app logic + JSON load/save
├─ main.py # simple CLI entrypoint (menu)
└─ (venv/) # your local virtualenv (ignored)

## Quick Start

```bash
# 1) Create & activate a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

# 2) (No external deps, but keep a requirements file if you want)
pip install -r requirements.txt

# 3) Run
python main.py

USAGE
=== Book Catalog ===
[1] Show all books
[2] Search
[3] Add book
[4] Add rating
[5] Delete book
[0] Exit

Data file: book_app/catalog.json is created on first run and updated after changes.

Note: catalog.json is considered runtime data — add it to .gitignore so personal data isn’t committed.

