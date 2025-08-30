from storage import load_data, save_data

TRANSACTIONS_FILE = "data/transactions.json"

def get_transactions():
    return load_data(TRANSACTIONS_FILE)

def save_transactions(transactions):
    save_data(TRANSACTIONS_FILE, transactions)

def record_borrow(book_id, member_id):
    transactions = get_transactions()
    transactions.append({"book_id": book_id, "member_id": member_id, "status": "borrowed"})
    save_transactions(transactions)

def record_return(book_id, member_id):
    transactions = get_transactions()
    for t in transactions:
        if t["book_id"] == book_id and t["member_id"] == member_id and t["status"] == "borrowed":
            t["status"] = "returned"
            break
    save_transactions(transactions)

def borrowed_books_by_member(member_id):
    transactions = get_transactions()
    return [t for t in transactions if t["member_id"] == member_id and t["status"] == "borrowed"]


