
import tkinter as tk
from tkinter import ttk, messagebox
from database import create_connection


class CustomersPage:
    def __init__(self, parent):
        self.parent = parent

        tk.Label(
            parent,
            text="Customer Management",
            font=("Arial", 24, "bold"),
            bg="#F4F6F9",
            fg="#202C3B"
        ).pack(anchor="w", pady=(0, 20))

        search_frame = tk.Frame(parent, bg="#F4F6F9")
        search_frame.pack(fill="x", pady=10)

        self.search_entry = tk.Entry(
            search_frame, font=("Arial", 12), width=35
        )
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_customers,
            bg="#202C3B",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_customers,
            bg="#667085",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        columns = (
            "ID", "First Name", "Last Name",
            "Email", "Phone", "Registration Date"
        )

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
        button_frame = tk.Frame(self.parent, bg="#F4F6F9")
        button_frame.pack(fill="x", pady=10)

        tk.Button(
            button_frame, text="Add Customer",
            command=self.add_customer,
            bg="#198754", fg="white", padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame, text="Update Customer",
            command=self.update_customer,
            bg="#0D6EFD", fg="white", padx=15
        ).pack(side="left", padx=5)
        self.load_customers()

    def load_customers(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        connection = create_connection()

        if connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT customer_id, first_name, last_name,
                       email, phone, registration_date
                FROM Customer
                ORDER BY customer_id
            """)

            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)

            cursor.close()
            connection.close()

    def search_customers(self):
        keyword = self.search_entry.get().strip()

        for item in self.tree.get_children():
            self.tree.delete(item)

        connection = create_connection()

        if connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT customer_id, first_name, last_name,
                       email, phone, registration_date
                FROM Customer
                WHERE first_name LIKE %s
                   OR last_name LIKE %s
                   OR email LIKE %s
                ORDER BY customer_id
            """, (
                f"%{keyword}%",
                f"%{keyword}%",
                f"%{keyword}%"
            ))

            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)

            cursor.close()
            connection.close()



    def add_customer(self):
        window = tk.Toplevel(self.parent)
        window.title("Add Customer")
        window.geometry("400x430")
        window.configure(bg="#F4F6F9")
        window.transient(self.parent.winfo_toplevel())
        window.grab_set()

        fields = ["First Name", "Last Name", "Email",
                  "Password", "Phone"]

        entries = {}

        tk.Label(
            window, text="Add New Customer",
            font=("Arial", 20, "bold"),
            bg="#F4F6F9", fg="#202C3B"
        ).pack(pady=15)

        for field in fields:
            tk.Label(
                window, text=field,
                bg="#F4F6F9", font=("Arial", 11)
            ).pack(anchor="w", padx=35)

            entry = tk.Entry(
                window, font=("Arial", 11), width=35,
                show="*" if field == "Password" else ""
            )
            entry.pack(padx=35, pady=(3, 10))
            entries[field] = entry

        def save_customer():
            first = entries["First Name"].get().strip()
            last = entries["Last Name"].get().strip()
            email = entries["Email"].get().strip()
            password = entries["Password"].get()
            phone = entries["Phone"].get().strip()

            if not all([first, last, email, password]):
                messagebox.showwarning(
                    "Missing Information",
                    "Fill in all required fields."
                )
                return

            import hashlib
            password_hash = hashlib.sha256(
                password.encode()
            ).hexdigest()

            connection = create_connection()

            if connection:
                cursor = connection.cursor()

                try:
                    cursor.execute("""
                        INSERT INTO Customer
                        (first_name, last_name, email,
                         password_hash, phone, registration_date)
                        VALUES (%s, %s, %s, %s, %s, NOW())
                    """, (
                        first, last, email,
                        password_hash, phone or None
                    ))

                    connection.commit()

                    messagebox.showinfo(
                        "Success",
                        "Customer added successfully!"
                    )

                    window.destroy()
                    self.load_customers()

                except Exception as e:
                    connection.rollback()
                    messagebox.showerror(
                        "Database Error", str(e)
                    )

                finally:
                    cursor.close()
                    connection.close()

        tk.Button(
            window, text="Save Customer",
            command=save_customer,
            bg="#198754", fg="white",
            font=("Arial", 11, "bold"),
            padx=20, pady=8
        ).pack(pady=15)

    def update_customer(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select a customer."
            )
            return

        values = self.tree.item(selected[0], "values")
        customer_id = values[0]

        window = tk.Toplevel(self.parent)
        window.title("Update Customer")
        window.geometry("400x370")
        window.configure(bg="#F4F6F9")
        window.transient(self.parent.winfo_toplevel())
        window.grab_set()

        fields = {
            "First Name": values[1],
            "Last Name": values[2],
            "Email": values[3],
            "Phone": values[4] or ""
        }

        entries = {}

        tk.Label(
            window, text="Update Customer",
            font=("Arial", 20, "bold"),
            bg="#F4F6F9", fg="#202C3B"
        ).pack(pady=15)

        for field, value in fields.items():
            tk.Label(
                window, text=field,
                bg="#F4F6F9", font=("Arial", 11)
            ).pack(anchor="w", padx=35)

            entry = tk.Entry(
                window, font=("Arial", 11), width=35
            )
            entry.pack(padx=35, pady=(3, 10))
            entry.insert(0, str(value))
            entries[field] = entry

        def save_changes():
            first = entries["First Name"].get().strip()
            last = entries["Last Name"].get().strip()
            email = entries["Email"].get().strip()
            phone = entries["Phone"].get().strip()

            if not first or not last or not email:
                messagebox.showwarning(
                    "Missing Information",
                    "Fill in all required fields."
                )
                return

            connection = create_connection()

            if connection:
                cursor = connection.cursor()

                try:
                    cursor.execute("""
                        UPDATE Customer
                        SET first_name = %s,
                            last_name = %s,
                            email = %s,
                            phone = %s
                        WHERE customer_id = %s
                    """, (
                        first, last, email,
                        phone or None, customer_id
                    ))

                    connection.commit()

                    messagebox.showinfo(
                        "Success",
                        "Customer updated successfully!"
                    )

                    window.destroy()
                    self.load_customers()

                except Exception as e:
                    connection.rollback()
                    messagebox.showerror(
                        "Database Error", str(e)
                    )

                finally:
                    cursor.close()
                    connection.close()

        tk.Button(
            window, text="Save Changes",
            command=save_changes,
            bg="#0D6EFD", fg="white",
            font=("Arial", 11, "bold"),
            padx=20, pady=8
        ).pack(pady=15)
