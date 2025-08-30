from textual.widgets import Static, Input, Button
from textual.containers import Vertical
from textual.widget import Widget
from books import borrow_book_by_id, return_book_by_id
from transactions import record_borrow, record_return

class BorrowBookWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.book_input = Input(placeholder="Book ID")
        self.member_input = Input(placeholder="Member ID")
        self.submit_btn = Button(label="Borrow")

    async def on_mount(self):
        await self.mount(Static("Borrow Book:"))
        await self.mount(self.book_input)
        await self.mount(self.member_input)
        await self.mount(self.submit_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.submit_btn:  # <-- use event.button
            try:
                book_id = int(self.book_input.value)
                member_id = int(self.member_input.value)
            except ValueError:
                await self.remove_children()
                await self.mount(Static("Invalid ID(s)."))
                return
            book, msg = borrow_book_by_id(book_id)
            if book:
                record_borrow(book_id, member_id)
            await self.remove_children()
            await self.mount(Static(msg))


class ReturnBookWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.book_input = Input(placeholder="Book ID")
        self.member_input = Input(placeholder="Member ID")
        self.submit_btn = Button(label="Return")

    async def on_mount(self):
        await self.mount(Static("Return Book:"))
        await self.mount(self.book_input)
        await self.mount(self.member_input)
        await self.mount(self.submit_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.submit_btn:  # <-- use event.button
            try:
                book_id = int(self.book_input.value)
                member_id = int(self.member_input.value)
            except ValueError:
                await self.remove_children()
                await self.mount(Static("Invalid ID(s)."))
                return
            book, msg = return_book_by_id(book_id)
            if book:
                record_return(book_id, member_id)
            await self.remove_children()
            await self.mount(Static(msg))
