from storage import load_data, save_data

BOOKS_FILE = "data/books.json"

def get_books():
    return load_data(BOOKS_FILE)

def save_books(books):
    save_data(BOOKS_FILE, books)

def add_book(title, author, year=None, isbn=None, copies=1):
    books = get_books()
    book_id = len(books) + 1
    books.append({
        "id": book_id,
        "title": title,
        "author": author,
        "year": year,
        "isbn": isbn,
        "copies": copies
    })
    save_books(books)
    return f"Book '{title}' added successfully!"

def update_book(book_id, title=None, author=None, year=None, isbn=None, copies=None):
    books = get_books()
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return "Book not found."
    if title: book["title"] = title
    if author: book["author"] = author
    if year: book["year"] = year
    if isbn: book["isbn"] = isbn
    if copies is not None: book["copies"] = copies
    save_books(books)
    return f"Book '{book['title']}' updated successfully!"

def delete_book(book_id):
    books = get_books()
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return "Book not found."
    books = [b for b in books if b["id"] != book_id]
    save_books(books)
    return f"Book '{book['title']}' deleted successfully!"

def search_books(query):
    query = query.lower()
    books = get_books()
    return [b for b in books if query in (b["title"] or "").lower() or query in (b["author"] or "").lower() or query in (b["isbn"] or "").lower()]

def borrow_book_by_id(book_id):
    books = get_books()
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return None, "Book not found."
    if book["copies"] <= 0:
        return None, "No copies available."
    book["copies"] -= 1
    save_books(books)
    return book, f"Book '{book['title']}' borrowed."

def return_book_by_id(book_id):
    books = get_books()
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return None, "Book not found."
    book["copies"] += 1
    save_books(books)
    return book, f"Book '{book['title']}' returned."
