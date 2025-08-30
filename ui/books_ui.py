from textual.widgets import DataTable, Static, Input, Button
from textual.containers import Vertical, Horizontal
from textual.widget import Widget
from books import get_books, add_book, update_book, delete_book, search_books
from transactions import borrowed_books_by_member

class AddBookWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.title_input = Input(placeholder="Title")
        self.author_input = Input(placeholder="Author")
        self.year_input = Input(placeholder="Year")
        self.isbn_input = Input(placeholder="ISBN")
        self.copies_input = Input(placeholder="Copies")
        self.submit_btn = Button(label="Add Book")

    async def on_mount(self):
        await self.mount(Static("Enter new book details:"))
        await self.mount(self.title_input)
        await self.mount(self.author_input)
        await self.mount(self.year_input)
        await self.mount(self.isbn_input)
        await self.mount(self.copies_input)
        await self.mount(self.submit_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.submit_btn:
            title = self.title_input.value
            author = self.author_input.value
            year = self.year_input.value
            isbn = self.isbn_input.value
            try:
                copies = int(self.copies_input.value)
            except ValueError:
                copies = 1
            msg = add_book(title, author, year, isbn, copies)
            await self.remove_children()
            await self.mount(Static(msg))

async def show_books(container: Widget):
    await container.remove_children()
    table = DataTable()
    table.add_columns("ID", "Title", "Author", "Year", "ISBN", "Copies")
    for b in get_books():
        table.add_row(
            str(b["id"]), b.get("title", ""), b.get("author", ""),
            str(b.get("year", "")), str(b.get("isbn", "")), str(b.get("copies", ""))
        )
    await container.mount(table)

class SearchBookWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.query_input = Input(placeholder="Search by title, author, ISBN")
        self.search_btn = Button(label="Search")

    async def on_mount(self):
        await self.mount(Static("Search books:"))
        await self.mount(self.query_input)
        await self.mount(self.search_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.search_btn:
            query = self.query_input.value
            results = search_books(query)
            await self.remove_children()
            if not results:
                await self.mount(Static("No books found."))
                return
            table = DataTable()
            table.add_columns("ID", "Title", "Author", "Year", "ISBN", "Copies")
            for b in results:
                table.add_row(
                    str(b["id"]), b.get("title", ""), b.get("author", ""),
                    str(b.get("year", "")), str(b.get("isbn", "")), str(b.get("copies", ""))
                )
            await self.mount(table)

class UpdateBookWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.book_id_input = Input(placeholder="Book ID to update")
        self.title_input = Input(placeholder="New Title")
        self.author_input = Input(placeholder="New Author")
        self.year_input = Input(placeholder="New Year")
        self.isbn_input = Input(placeholder="New ISBN")
        self.copies_input = Input(placeholder="New Copies")
        self.submit_btn = Button(label="Update Book")

    async def on_mount(self):
        await self.mount(Static("Update book details:"))
        await self.mount(self.book_id_input)
        await self.mount(self.title_input)
        await self.mount(self.author_input)
        await self.mount(self.year_input)
        await self.mount(self.isbn_input)
        await self.mount(self.copies_input)
        await self.mount(self.submit_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.submit_btn:
            try:
                book_id = int(self.book_id_input.value)
            except ValueError:
                await self.remove_children()
                await self.mount(Static("Invalid Book ID"))
                return
            title = self.title_input.value or None
            author = self.author_input.value or None
            year = self.year_input.value or None
            isbn = self.isbn_input.value or None
            copies = None
            try:
                if self.copies_input.value:
                    copies = int(self.copies_input.value)
            except ValueError:
                copies = None
            msg = update_book(book_id, title, author, year, isbn, copies)
            await self.remove_children()
            await self.mount(Static(msg))

class DeleteBookWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.book_id_input = Input(placeholder="Book ID to delete")
        self.delete_btn = Button(label="Delete Book")

    async def on_mount(self):
        await self.mount(Static("Delete book:"))
        await self.mount(self.book_id_input)
        await self.mount(self.delete_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.delete_btn:
            try:
                book_id = int(self.book_id_input.value)
            except ValueError:
                await self.remove_children()
                await self.mount(Static("Invalid Book ID"))
                return
            msg = delete_book(book_id)
            await self.remove_children()
            await self.mount(Static(msg))
