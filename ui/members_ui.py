from textual.widgets import DataTable, Static, Input, Button
from textual.containers import Vertical
from textual.widget import Widget
from members import get_members, add_member, update_member, delete_member
from transactions import borrowed_books_by_member
from books import get_books

class AddMemberWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.name_input = Input(placeholder="Name")
        self.email_input = Input(placeholder="Email")
        self.submit_btn = Button(label="Add Member")

    async def on_mount(self):
        await self.mount(Static("Add new member:"))
        await self.mount(self.name_input)
        await self.mount(self.email_input)
        await self.mount(self.submit_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.submit_btn:
            name = self.name_input.value
            email = self.email_input.value
            msg = add_member(name, email)
            await self.remove_children()
            await self.mount(Static(msg))

async def show_members(container: Widget):
    await container.remove_children()
    table = DataTable()
    table.add_columns("ID", "Name", "Email", "Borrowed Books")
    for m in get_members():
        borrowed = borrowed_books_by_member(m["id"])
        borrowed_titles = ", ".join(
            [next((b["title"] for b in get_books() if b["id"] == t["book_id"]), "") for t in borrowed]
        )
        table.add_row(str(m["id"]), m["name"], m["email"], borrowed_titles)
    await container.mount(table)

class UpdateMemberWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.member_id_input = Input(placeholder="Member ID")
        self.name_input = Input(placeholder="New Name")
        self.email_input = Input(placeholder="New Email")
        self.submit_btn = Button(label="Update Member")

    async def on_mount(self):
        await self.mount(Static("Update member:"))
        await self.mount(self.member_id_input)
        await self.mount(self.name_input)
        await self.mount(self.email_input)
        await self.mount(self.submit_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.submit_btn:
            try:
                member_id = int(self.member_id_input.value)
            except ValueError:
                await self.remove_children()
                await self.mount(Static("Invalid Member ID"))
                return
            name = self.name_input.value or None
            email = self.email_input.value or None
            msg = update_member(member_id, name, email)
            await self.remove_children()
            await self.mount(Static(msg))

class DeleteMemberWidget(Vertical):
    def __init__(self):
        super().__init__()
        self.member_id_input = Input(placeholder="Member ID")
        self.delete_btn = Button(label="Delete Member")

    async def on_mount(self):
        await self.mount(Static("Delete member:"))
        await self.mount(self.member_id_input)
        await self.mount(self.delete_btn)

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button is self.delete_btn:
            try:
                member_id = int(self.member_id_input.value)
            except ValueError:
                await self.remove_children()
                await self.mount(Static("Invalid Member ID"))
                return
            msg = delete_member(member_id)
            await self.remove_children()
            await self.mount(Static(msg))
