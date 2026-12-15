
import tkinter as tk
from tkinter import ttk, messagebox
from database import create_connection


class BooksPage:
    def __init__(self, parent):
        self.parent = parent

        title = tk.Label(
            parent,
            text="Book Management",
            font=("Arial", 24, "bold"),
            bg="#F4F6F9",
            fg="#202C3B"
        )
        title.pack(anchor="w", pady=(0, 20))

        search_frame = tk.Frame(parent, bg="#F4F6F9")
        search_frame.pack(fill="x", pady=10)

        self.search_entry = tk.Entry(search_frame, font=("Arial", 12), width=35)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_books,
            bg="#202C3B",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_books,
            bg="#667085",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        columns = ("ID", "Title", "Price", "Stock", "Category")

        self.tree = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            height=18
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140)

        self.tree.pack(fill="both", expand=True, pady=15)

        button_frame = tk.Frame(parent, bg="#F4F6F9")
        button_frame.pack(fill="x", pady=10)

        tk.Button(
            button_frame,
            text="Add Book",
            command=self.add_book,
            bg="#198754",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Update Book",
            command=self.update_book,
            bg="#0D6EFD",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Delete Book",
            command=self.delete_book,
            bg="#DC3545",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        self.load_books()

    def load_books(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        connection = create_connection()
        if connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT b.book_id, b.title, b.price,
                       b.stock_quantity, c.category_name
                FROM Book b
                INNER JOIN Category c
                ON b.category_id = c.category_id
                ORDER BY b.book_id
            """)

            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)

            cursor.close()
            connection.close()

    def search_books(self):
        keyword = self.search_entry.get().strip()

        for item in self.tree.get_children():
            self.tree.delete(item)

        connection = create_connection()
        if connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT DISTINCT b.book_id, b.title, b.price,
                       b.stock_quantity, c.category_name
                FROM Book b
                INNER JOIN Category c
                    ON b.category_id = c.category_id
                LEFT JOIN BookAuthor ba
                    ON b.book_id = ba.book_id
                LEFT JOIN Author a
                    ON ba.author_id = a.author_id
                WHERE b.title LIKE %s
                   OR c.category_name LIKE %s
                   OR a.first_name LIKE %s
                   OR a.last_name LIKE %s
            """, (
                f"%{keyword}%",
                f"%{keyword}%",
                f"%{keyword}%",
                f"%{keyword}%"
            ))

            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)

            cursor.close()
            connection.close()

    
    def add_book(self):
        window = tk.Toplevel(self.parent)
        window.title("Add New Book")
        window.geometry("400x450")
        window.configure(bg="#F4F6F9")
        window.transient(self.parent.winfo_toplevel())
        window.grab_set()

        fields = [
            ("Book Title", "title"),
            ("ISBN", "isbn"),
            ("Price", "price"),
            ("Stock Quantity", "stock"),
            ("Category ID", "category")
        ]

        entries = {}

        tk.Label(
            window,
            text="Add New Book",
            font=("Arial", 20, "bold"),
            bg="#F4F6F9",
            fg="#202C3B"
        ).pack(pady=15)

        for label, key in fields:
            tk.Label(
                window,
                text=label,
                bg="#F4F6F9",
                font=("Arial", 11)
            ).pack(anchor="w", padx=35)

            entry = tk.Entry(window, font=("Arial", 11), width=35)
            entry.pack(padx=35, pady=(3, 10))

            entries[key] = entry

        def save_book():
            title = entries["title"].get().strip()
            isbn = entries["isbn"].get().strip()
            price = entries["price"].get().strip()
            stock = entries["stock"].get().strip()
            category = entries["category"].get().strip()

            if not all([title, isbn, price, stock, category]):
                messagebox.showwarning(
                    "Missing Information",
                    "Please fill in all fields."
                )
                return

            try:
                price = float(price)
                stock = int(stock)
                category = int(category)

                if price <= 0 or stock < 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Enter a positive price, non-negative stock and valid IDs."
                )
                return

            connection = create_connection()

            if connection:
                cursor = connection.cursor()

                try:
                    cursor.execute("""
                        INSERT INTO Book
                        (title, isbn, price, stock_quantity, category_id)
                        VALUES (%s, %s, %s, %s, %s)
                    """, (title, isbn, price, stock, category))

                    connection.commit()

                    messagebox.showinfo(
                        "Success",
                        "Book added successfully!"
                    )

                    window.destroy()
                    self.load_books()

                except Exception as e:
                    connection.rollback()
                    messagebox.showerror("Database Error", str(e))

                finally:
                    cursor.close()
                    connection.close()

        tk.Button(
            window,
            text="Save Book",
            command=save_book,
            bg="#198754",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8
        ).pack(pady=15)


    def update_book(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select a book to update."
            )
            return

        values = self.tree.item(selected[0], "values")
        book_id = values[0]

        connection = create_connection()
        if not connection:
            return

        cursor = connection.cursor()

        cursor.execute(
            "SELECT title, isbn, price, stock_quantity, category_id "
            "FROM Book WHERE book_id = %s",
            (book_id,)
        )

        book = cursor.fetchone()
        cursor.close()
        connection.close()

        if not book:
            messagebox.showerror("Error", "Book not found.")
            return

        window = tk.Toplevel(self.parent)
        window.title("Update Book")
        window.geometry("400x450")
        window.configure(bg="#F4F6F9")
        window.transient(self.parent.winfo_toplevel())
        window.grab_set()

        fields = [
            ("Book Title", book[0]),
            ("ISBN", book[1]),
            ("Price", book[2]),
            ("Stock Quantity", book[3]),
            ("Category ID", book[4])
        ]

        entries = {}

        tk.Label(
            window,
            text="Update Book",
            font=("Arial", 20, "bold"),
            bg="#F4F6F9",
            fg="#202C3B"
        ).pack(pady=15)

        for label, value in fields:
            tk.Label(
                window,
                text=label,
                bg="#F4F6F9",
                font=("Arial", 11)
            ).pack(anchor="w", padx=35)

            entry = tk.Entry(window, font=("Arial", 11), width=35)
            entry.pack(padx=35, pady=(3, 10))
            entry.insert(0, str(value))

            entries[label] = entry

        def save_changes():
            try:
                title = entries["Book Title"].get().strip()
                isbn = entries["ISBN"].get().strip()
                price = float(entries["Price"].get())
                stock = int(entries["Stock Quantity"].get())
                category = int(entries["Category ID"].get())

                if not title or not isbn or price <= 0 or stock < 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Please enter valid book information."
                )
                return

            connection = create_connection()
            if connection:
                cursor = connection.cursor()

                try:
                    cursor.execute("""
                        UPDATE Book
                        SET title = %s,
                            isbn = %s,
                            price = %s,
                            stock_quantity = %s,
                            category_id = %s
                        WHERE book_id = %s
                    """, (
                        title, isbn, price, stock, category, book_id
                    ))

                    connection.commit()

                    messagebox.showinfo(
                        "Success",
                        "Book updated successfully!"
                    )

                    window.destroy()
                    self.load_books()

                except Exception as e:
                    connection.rollback()
                    messagebox.showerror("Database Error", str(e))

                finally:
                    cursor.close()
                    connection.close()

        tk.Button(
            window,
            text="Save Changes",
            command=save_changes,
            bg="#0D6EFD",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8
        ).pack(pady=15)

    
    def delete_book(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select a book to delete."
            )
            return

        values = self.tree.item(selected[0], "values")
        book_id = values[0]
        book_title = values[1]

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete '{book_title}'?"
        )

        if not confirm:
            return

        connection = create_connection()

        if connection:
            cursor = connection.cursor()

            try:
                cursor.execute(
                    "DELETE FROM Book WHERE book_id = %s",
                    (book_id,)
                )

                connection.commit()

                messagebox.showinfo(
                    "Success",
                    "Book deleted successfully!"
                )

                self.load_books()

            except Exception as e:
                connection.rollback()
                messagebox.showerror(
                    "Delete Error",
                    "This book may be linked to an existing order.\n\n"
                    + str(e)
                )

            finally:
                cursor.close()
                connection.close()

