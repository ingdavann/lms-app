# 📚 LMS-APP

A simple **Library Management System (LMS)** built with Python to manage books, members, and transactions.

## 🚀 Features
- 📖 Manage books (add, update, delete, search).
- 👥 Manage library members.
- 🔄 Track borrowing and returning of books.
- 💾 Store data using file handling (text/JSON/CSV).
- 🛠 Modular design with separate files for each functionality.

## 📂 Project Structure
```
LMS-APP/
│── app.py           # Main entry point of the application
│── books.py         # Manage books (add, update, delete, search)
│── members.py       # Manage members (register, update, remove)
│── transactions.py  # Borrowing and returning books
│── storage.py       # File handling and storage logic
│── ui/              # UI-related components
│── data/            # Folder to store data files (books, members, transactions)
│── README.md        # Project documentation
│── env/             # Virtual environment (not pushed to git)
```

## 🏃 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/LMS-APP.git
   cd LMS-APP
   ```
2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv env
   source env/bin/activate   # On Linux/Mac
   env\Scripts\activate      # On Windows
   ```
3. Run the main app:
   ```bash
   python app.py
   ```

## 📦 Dependencies
- Python 3.x
- Textual / Rich for UI (if you plan to use it)

## 🤝 Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you’d like to change.

## 📄 License
This project is licensed under the Ing Davann License.
