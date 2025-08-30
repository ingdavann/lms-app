from textual.widgets import DataTable, Static
from textual.containers import VerticalScroll
from books import get_books
from members import get_members
from transactions import get_transactions

class ReportsWidget(VerticalScroll):
    """Show borrowed books and most popular books."""

    async def on_mount(self):
        await self.mount(Static("[b]📊 Library Reports[/b]\n"))

        await self.show_borrowed_books()
        await self.show_most_popular_books()

    async def show_borrowed_books(self):
        await self.mount(Static("\n[b]📚 Borrowed Books per Member[/b]"))
        table = DataTable()
        table.add_columns("Member", "Book Title")
        table.expand = True

        members = get_members()
        books = get_books()
        transactions = get_transactions()

        for t in transactions:
            if t.get("status") == "borrowed":
                member = next((m for m in members if m["id"] == t["member_id"]), None)
                book = next((b for b in books if b["id"] == t["book_id"]), None)
                if member and book:
                    table.add_row(member["name"], book["title"])

        await self.mount(table)

    async def show_most_popular_books(self):
        await self.mount(Static("\n[b]🏆 Most Popular Books (Borrow Count)[/b]"))
        table = DataTable()
        table.add_columns("Book Title", "Times Borrowed")
        table.expand = True

        transactions = get_transactions()
        books = get_books()
        borrow_count = {}
        for t in transactions:
            bid = t["book_id"]
            borrow_count[bid] = borrow_count.get(bid, 0) + 1

        for bid, count in borrow_count.items():
            book = next((b for b in books if b["id"] == bid), None)
            if book:
                table.add_row(book["title"], str(count))
