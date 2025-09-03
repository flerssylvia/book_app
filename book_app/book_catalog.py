# Step 1 - startup data + display

#1) create a catalog list with at least three books (different years, some with ratings, some without)
#2) Write a function average(ratings) -> float that returns the average of the list of ratings (if the list is empty → 0.0).
#3) Write a function show_all(catalog) that lists each book
import json, os
CATALOG_PATH = os.path.join(os.path.dirname(__file__), "catalog.json")

_default_catalog = [
    {'title': 'Harry Potter', 'author': 'JK Rowling', 'year': 2001, 'ratings': [10, 8, 7, 9]},
    {'title': 'The Great Gatsby', 'author': 'F. Scott Fitzgerald', 'year': 1992, 'ratings': []},
    {'title': 'The Stand', 'author': 'Stephen King', 'year': 2011, 'ratings': [10, 6, 9]}
]

def load_catalog(path: str = CATALOG_PATH):
    global catalog
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            catalog = json.load(f)
    else:
        catalog = _default_catalog.copy()
        save_catalog(path)

def save_catalog(path: str = CATALOG_PATH):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
def average_ratings(ratings):
    if ratings:
        return sum(ratings)/len(ratings)
    else:
        return 0.0

def show_all():
    if not catalog:
        print('Catalog is empty')
    else:
        for book in catalog:
            avg = average_ratings(book['ratings'])
            print(f"Tytuł: {book['title']} — Autor: {book['author']} ({book['year']}) | Oceny: {book['ratings']} | Średnia: {avg:.2f}")



#Step 2
#Write a function search(catalog, phrase) -> list[dict] that:
#matches partially by title or author (case-insensitive),
#returns a list of matching books.
#Print the results in the same format as in show_all.
#Criterion: search(catalog, "du") returns, for example, "Dune."

def search ():
    phrase = input('Type title or author phrase: ').strip().lower()
    result = [
        book for book in catalog
        if phrase in str(book['title']).lower() or phrase in str(book['author']).lower()
    ]
    if not result:
        print('No results\n')
        return
    print('\n --- Search results ---')
    for book in result:
        print(f"- {book['title']} — {book['author']}' - {book['year']} | Average ratings: {average_ratings(book['ratings']):.1f}")
    print()


#Step 3 Adding a Book
#Tasks: Write a function add_book(catalog, title, author, year) -> Boolean that:
#checks if the year is an integer,
#checks for duplicates (same title and author → don't add),
#adds a book with an empty list of ratings: "ratings": [],
#returns True/False depending on success.
#After adding, call the show_all function to confirm.
#Criteria: After adding, the new item is in the catalog without duplicates.

def add_book():
    new_title = input('Add the new book to the catalog, title: ').strip()
    new_author = input('Add the new book to the catalog, author: ').strip()

    if not new_author or not new_title:
        print('Title or author can not be empty. Adding book cancelled.\n')

    try:
        year = int(input('Year: '))
    except ValueError:
        print('Year must be in numbers. Cancelled.\n')
        return

    is_duplicate = any(
        book['title'].lower() == new_title.lower() and book['author'].lower() == new_author.lower()
        for book in catalog
            )


    if is_duplicate:
        print('This book is already in catalog.')
        return False

    catalog.append({"title": new_title, "author": new_author, "year": year, "ratings": []})
    save_catalog()
    print('Book has been added\n')
    return True


# Step 4: Adding a Rating
# Tasks:
# Write a function add_rating(catalog, title, rating) -> bool that:
# finds a book by title (ignore case),
# validates that the rating is an int in the range 1–10,
# appends the rating to the "ratings" list.
# After adding the ratings, display the average using srednia().
# Criterion: the average changes correctly after adding ratings.

def add_rating(input_title: str, rating: int) -> bool:
    clean_title = input_title.strip().lower()
    found_book = None

    for book in catalog:
        if book['title'].strip().lower() == clean_title:
            found_book = book

    if found_book is None:
        print('Book not found\n')
        return False

    if not (isinstance(rating, int) and (1 <= rating <= 10)):
        print('Rating must be between 1 and 10')
        return False

    found_book['ratings'].append(rating)
    save_catalog()
    avg = average_ratings(found_book['ratings'])
    print(f'Average rating for "{found_book["title"]}" is now {avg:.2f}\n')
    return True

#Step5 - delete a book

def delete_book() -> bool:
    phrase = input("Type title or author phrase (or 'exit' to cancel): ").strip()
    if not phrase or phrase.lower() == "exit":
        print("Cancelled.\n")
        return False

    key = phrase.lower()
    matches = [
        (i, book) for i, book in enumerate(catalog)
        if key in book["title"].lower() or key in book["author"].lower()
    ]

    if not matches:
        print("No results.\n")
        return False

    if len(matches) == 1:
        idx, book = matches[0]
        print(f'Found: [{idx}] "{book["title"]}" — {book["author"]} ({book["year"]})')
        confirm = input("Delete this book? [y/N]: ").strip().lower()
        if confirm != "y":
            print("Cancelled.\n")
            return False
        removed = catalog.pop(idx)

        try:
            save_catalog()
        except NameError:
            pass
        print(f'Deleted: "{removed["title"]}" — {removed["author"]}\n')
        return True


    print("\nMultiple matches:")
    for idx, book in matches:
        print(f'  [{idx}] "{book["title"]}" — {book["author"]} ({book["year"]})')
    print()

    choice = input("Type index to delete (or 'exit' to cancel): ").strip().lower()
    if choice == "exit":
        print("Cancelled.\n")
        return False


    if not choice.isdigit():
        print("Index must be a number.\n")
        return False
    idx = int(choice)
    if not (0 <= idx < len(catalog)):
        print("Index out of range.\n")
        return False


    book = catalog[idx]
    confirm = input(f'Confirm delete "{book["title"]}" — {book["author"]}? [y/N]: ').strip().lower()
    if confirm != "y":
        print("Cancelled.\n")
        return False

    removed = catalog.pop(idx)
    try:
        save_catalog()
    except NameError:
        pass
    print(f'Deleted: "{removed["title"]}" — {removed["author"]}\n')
    return True





