# Online Bookstore Management System

A desktop application for managing an online bookstore database. The application is built with **Python**, **Tkinter**, and **MySQL**.

## Features

- **Dashboard:** Displays live totals for books, customers, orders, and pending orders.
- **Books:** Browse and search book records, and add or update book information.
- **Customers:** Browse and search customer records, and add or update customer information.
- **Orders:** Browse and search orders, view order details, and update order statuses.

> Note: The application requires an existing MySQL database. The database schema and sample data must be created before launching the application.

## Technologies

- Python 3
- Tkinter (Python desktop GUI)
- MySQL
- mysql-connector-python
- python-dotenv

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
└── .gitignore
```

## Requirements

- Python 3 installed
- MySQL Server running
- The `OnlineBookstoreDB` database created with the tables expected by the application

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/NalanSeker/OnlineBookstoreApp.git
   cd OnlineBookstoreApp
   ```

2. (Recommended) Create and activate a virtual environment:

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

3. Install the Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a local file named `.env` in the project root, using the following template:

   ```env
   DB_HOST=localhost
   DB_USER=your_mysql_username
   DB_PASSWORD=your_mysql_password
   DB_NAME=OnlineBookstoreDB
   ```

   Replace the example values with your own MySQL connection details. **Never commit your real `.env` file or database password to GitHub.**

5. Make sure the MySQL database and its tables are already created, then run:

   ```bash
   python main.py
   ```

## Database Configuration

The application reads the MySQL connection settings from environment variables:

- `DB_HOST`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`

These values are loaded by `database.py` using `python-dotenv`.

## Notes

- Each user must configure their own local MySQL connection.
- The database must be reachable from the computer running the application.
- The `.env` file is intentionally excluded from version control.
- The SQL database setup script should be imported into MySQL before running the application.

## Author

Nalan Seker

## License

No license has been specified for this repository.
