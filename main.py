
import tkinter as tk
from tkinter import ttk, messagebox
from database import create_connection
from books import BooksPage
from customers import CustomersPage
from orders import OrdersPage


class OnlineBookstoreApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Online Bookstore Management System")
        self.root.geometry("1100x700")
        self.root.configure(bg="#F4F6F9")

        self.sidebar = tk.Frame(
            root, bg="#202C3B", width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.content = tk.Frame(root, bg="#F4F6F9")
        self.content.pack(
            side="left", fill="both", expand=True,
            padx=30, pady=30
        )

        self.create_sidebar()
        self.show_dashboard()

    def create_sidebar(self):
        tk.Label(
            self.sidebar,
            text="ONLINE BOOKSTORE",
            bg="#202C3B",
            fg="white",
            font=("Arial", 16, "bold")
        ).pack(pady=30)

        menu_items = [
            ("Dashboard", self.show_dashboard),
            ("Books", self.show_books),
            ("Customers", self.show_customers),
            ("Orders", self.show_orders),
            ("Exit", self.root.destroy)
        ]

        for text, command in menu_items:
            tk.Button(
                self.sidebar,
                text=text,
                command=command,
                font=("Arial", 12),
                bg="#202C3B",
                fg="white",
                activebackground="#34495E",
                activeforeground="white",
                relief="flat",
                anchor="w",
                padx=25,
                pady=14
            ).pack(fill="x")

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    
    def show_dashboard(self):
        self.clear_content()

        tk.Label(
            self.content,
            text="Dashboard",
            font=("Arial", 25, "bold"),
            bg="#F4F6F9",
            fg="#202C3B"
        ).pack(anchor="w")

        tk.Label(
            self.content,
            text="Welcome to Online Bookstore Management System",
            font=("Arial", 12),
            bg="#F4F6F9",
            fg="#667085"
        ).pack(anchor="w", pady=10)

        # Get live statistics from MySQL
        total_books = 0
        total_customers = 0
        total_orders = 0
        pending_orders = 0

        connection = create_connection()

        if connection:
            cursor = connection.cursor()

            try:
                cursor.execute("""
                    SELECT
                        (SELECT COUNT(*) FROM Book),
                        (SELECT COUNT(*) FROM Customer),
                        (SELECT COUNT(*) FROM Orders),
                        (SELECT COUNT(*) FROM Orders
                        WHERE order_status = 'Pending')
                """)

                result = cursor.fetchone()

                if result:
                    total_books = result[0]
                    total_customers = result[1]
                    total_orders = result[2]
                    pending_orders = result[3]

            except Exception as e:
                messagebox.showerror(
                    "Database Error", str(e)
                )

            finally:
                cursor.close()
                connection.close()

        # Statistics cards
        cards_frame = tk.Frame(
            self.content,
            bg="#F4F6F9"
        )
        cards_frame.pack(fill="x", pady=20)

        cards = [
            ("Books", total_books, "Book inventory", "#2563EB"),
            ("Customers", total_customers, "Customer records", "#198754"),
            ("Orders", total_orders, "Order management", "#D97706"),
            ("Pending Orders", pending_orders, "Awaiting processing", "#7C3AED")
        ]

        for index, (title, value, description, color) in enumerate(cards):
            card = tk.Frame(
                cards_frame,
                bg="white",
                highlightbackground="#E4E7EC",
                highlightthickness=1,
                padx=20,
                pady=20
            )

            card.grid(
                row=0,
                column=index,
                padx=8,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=title,
                font=("Arial", 15, "bold"),
                bg="white",
                fg="#202C3B"
            ).pack(anchor="w")

            tk.Label(
                card,
                text=str(value),
                font=("Arial", 28, "bold"),
                bg="white",
                fg=color
            ).pack(anchor="w", pady=8)

            tk.Label(
                card,
                text=description,
                font=("Arial", 10),
                bg="white",
                fg="#667085"
            ).pack(anchor="w")

            cards_frame.grid_columnconfigure(
                index, weight=1
            )

        # Refresh button
        tk.Button(
            self.content,
            text="Refresh Dashboard",
            command=self.show_dashboard,
            bg="#202C3B",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=7
        ).pack(anchor="e", pady=10)


    def show_books(self):
        self.clear_content()
        BooksPage(self.content)

    def show_customers(self):
        self.clear_content()
        CustomersPage(self.content)

    def show_orders(self):
        self.clear_content()
        OrdersPage(self.content)


if __name__ == "__main__":
    connection = create_connection()

    if connection:
        connection.close()

        root = tk.Tk()
        app = OnlineBookstoreApp(root)
        root.mainloop()
    else:
        print("Could not connect to database.")
