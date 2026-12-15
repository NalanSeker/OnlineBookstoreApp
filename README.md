# Online Bookstore Management System

A Python desktop application for managing an online bookstore database. It uses **Tkinter** for the graphical user interface and **MySQL** for data storage.

## Features

- **Dashboard:** Displays live totals for books, customers, orders, and pending orders.
- **Books:** Browse and search book records; add and update book information.
- **Customers:** Browse and search customer records; add and update customer information.
- **Orders:** Browse and search orders, view order details, and update order statuses.

> The application requires an existing MySQL database with the schema expected by the application. Book deletion is not currently implemented.

## Technologies

- Python 3
- Tkinter
- MySQL
- `mysql-connector-python`
- `python-dotenv`

## Project Structure

```text
OnlineBookstoreApp/
├── main.py
├── database.py
├── books.py
├── customers.py
├── orders.py
├── requirements.txt
├── .env.example
├── .gitignore
└── screenshots/
```

## Requirements

- Python 3
- MySQL Server
- The `OnlineBookstoreDB` database and its required tables

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/NalanSeker/OnlineBookstoreApp.git
   cd OnlineBookstoreApp
   ```

2. (Recommended) Create and activate a virtual environment.

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a local `.env` file in the project root. You can copy the variable names from `.env.example` and enter your own MySQL credentials:

   ```env
   DB_HOST=localhost
   DB_USER=your_mysql_username
   DB_PASSWORD=your_mysql_password
   DB_NAME=OnlineBookstoreDB
   ```

   **Never upload your real `.env` file or database password to GitHub.**

5. Create/import the database and its tables in MySQL, then run:

   ```bash
   python main.py
   ```

## Database Configuration

The application reads these environment variables through `python-dotenv`:

- `DB_HOST`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`

Each user must configure their own MySQL connection. The MySQL server must be running and accessible from the computer running the application.

## Screenshots

Application screenshots will be added to the `screenshots/` folder.

## Author

Nalan Seker

## License

No license has been specified for this repository.
