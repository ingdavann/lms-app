from storage import load_data, save_data

MEMBERS_FILE = "data/members.json"

def get_members():
    return load_data(MEMBERS_FILE)

def save_members(members):
    save_data(MEMBERS_FILE, members)

def add_member(name, email):
    members = get_members()
    member_id = len(members) + 1
    members.append({"id": member_id, "name": name, "email": email})
    save_members(members)
    return f"Member '{name}' added successfully!"

def update_member(member_id, name=None, email=None):
    members = get_members()
    member = next((m for m in members if m["id"] == member_id), None)
    if not member:
        return "Member not found."
    if name: member["name"] = name
    if email: member["email"] = email
    save_members(members)
    return f"Member '{member['name']}' updated successfully!"

def delete_member(member_id):
    members = get_members()
    member = next((m for m in members if m["id"] == member_id), None)
    if not member:
        return "Member not found."
    members = [m for m in members if m["id"] != member_id]
    save_members(members)
    return f"Member '{member['name']}' deleted successfully!"
