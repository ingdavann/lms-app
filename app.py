from textual.app import App
from textual.widgets import Header, Footer, Button, Static
from textual.containers import Horizontal, Vertical, VerticalScroll

from ui.books_ui import (
    show_books, AddBookWidget, SearchBookWidget, UpdateBookWidget, DeleteBookWidget
)
from ui.members_ui import (
    show_members, AddMemberWidget, UpdateMemberWidget, DeleteMemberWidget
)
from ui.transactions_ui import BorrowBookWidget, ReturnBookWidget
from ui.reports_ui import ReportsWidget

class MenuPanel(VerticalScroll):
    """Dynamic menu panel with submenus."""

    def __init__(self, menu_type="main"):
        super().__init__()
        self.menu_type = menu_type
        self.buttons = []

    async def on_mount(self):
        await self.load_menu(self.menu_type)

    async def load_menu(self, menu_type):
        self.menu_type = menu_type
        await self.remove_children()
        self.buttons.clear()
        await self.mount(Static("📚 Library Menu" if menu_type=="main" else f"{menu_type.title()} Menu"))

        if menu_type == "main":
            options = [
                ("Books", "books"),
                ("Members", "members"),
                ("Transactions", "transactions"),
                ("Reports", "reports"),
                ("Quit", "quit")
            ]
        elif menu_type == "books":
            options = [
                ("View Books", "view_books"),
                ("Add Book", "add_book"),
                ("Search Book", "search_book"),
                ("Update Book", "update_book"),
                ("Delete Book", "delete_book"),
                ("Back", "main")
            ]
        elif menu_type == "members":
            options = [
                ("View Members", "view_members"),
                ("Add Member", "add_member"),
                ("Update Member", "update_member"),
                ("Delete Member", "delete_member"),
                ("Back", "main")
            ]
        elif menu_type == "transactions":
            options = [
                ("Borrow Book", "borrow_book"),
                ("Return Book", "return_book"),
                ("Back", "main")
            ]
        elif menu_type == "reports":
            options = [
                ("View Reports", "view_reports"),
                ("Back", "main")
            ]
        else:
            options = []

        for label, key in options:
            btn = Button(label, id=key)
            self.buttons.append(btn)
            await self.mount(btn)


class LibraryApp(App):
    """Library Management System with submenus."""

    async def on_mount(self):
        self.menu = MenuPanel()
        self.content_panel = Vertical()
        await self.mount(Header())
        await self.mount(Footer())
        await self.mount(Horizontal(self.menu, self.content_panel))

    async def on_button_pressed(self, event: Button.Pressed):
        option = event.button.id
        await self.content_panel.remove_children()

        # Main menu navigation
        if option in ["books", "members", "transactions", "reports", "main"]:
            await self.menu.load_menu(option)
            return

        # Book actions
        if option == "view_books":
            await show_books(self.content_panel)
        elif option == "add_book":
            await self.content_panel.mount(AddBookWidget())
        elif option == "search_book":
            await self.content_panel.mount(SearchBookWidget())
        elif option == "update_book":
            await self.content_panel.mount(UpdateBookWidget())
        elif option == "delete_book":
            await self.content_panel.mount(DeleteBookWidget())

        # Member actions
        elif option == "view_members":
            await show_members(self.content_panel)
        elif option == "add_member":
            await self.content_panel.mount(AddMemberWidget())
        elif option == "update_member":
            await self.content_panel.mount(UpdateMemberWidget())
        elif option == "delete_member":
            await self.content_panel.mount(DeleteMemberWidget())

        # Transactions
        elif option == "borrow_book":
            await self.content_panel.mount(BorrowBookWidget())
        elif option == "return_book":
            await self.content_panel.mount(ReturnBookWidget())

        # Reports
        elif option == "view_reports":
            await self.content_panel.mount(ReportsWidget())

        # Quit
        elif option == "quit":
            await self.action_quit()


if __name__ == "__main__":
    LibraryApp().run()

