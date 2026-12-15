
import tkinter as tk
from tkinter import ttk, messagebox
from database import create_connection


class OrdersPage:
    def __init__(self, parent):
        self.parent = parent

        tk.Label(
            parent,
            text="Order Management",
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
            command=self.search_orders,
            bg="#202C3B",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_orders,
            bg="#667085",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        columns = (
            "Order ID", "Customer", "Order Date",
            "Total Amount", "Status"
        )

        self.tree = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            height=18
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.pack(fill="both", expand=True, pady=15)

        button_frame = tk.Frame(parent, bg="#F4F6F9")
        button_frame.pack(fill="x", pady=10)

        tk.Button(
            button_frame,
            text="View Details",
            command=self.view_details,
            bg="#0D6EFD",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Update Status",
            command=self.update_status,
            bg="#198754",
            fg="white",
            padx=15
        ).pack(side="left", padx=5)

        self.load_orders()

    def load_orders(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        connection = create_connection()

        if connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT o.order_id,
                       CONCAT(c.first_name, ' ', c.last_name),
                       o.order_date,
                       o.total_amount,
                       o.order_status
                FROM Orders o
                INNER JOIN Customer c
                    ON o.customer_id = c.customer_id
                ORDER BY o.order_id
            """)

            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)

            cursor.close()
            connection.close()

    def search_orders(self):
        keyword = self.search_entry.get().strip()

        for item in self.tree.get_children():
            self.tree.delete(item)

        connection = create_connection()

        if connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT o.order_id,
                       CONCAT(c.first_name, ' ', c.last_name),
                       o.order_date,
                       o.total_amount,
                       o.order_status
                FROM Orders o
                INNER JOIN Customer c
                    ON o.customer_id = c.customer_id
                WHERE CAST(o.order_id AS CHAR) LIKE %s
                   OR c.first_name LIKE %s
                   OR c.last_name LIKE %s
                ORDER BY o.order_id
            """, (
                f"%{keyword}%",
                f"%{keyword}%",
                f"%{keyword}%"
            ))

            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)

            cursor.close()
            connection.close()

    def view_details(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select an order."
            )
            return

        order_id = self.tree.item(
            selected[0], "values"
        )[0]

        connection = create_connection()

        if connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT b.title, oi.quantity,
                       oi.unit_price,
                       oi.quantity * oi.unit_price
                FROM OrderItem oi
                INNER JOIN Book b
                    ON oi.book_id = b.book_id
                WHERE oi.order_id = %s
            """, (order_id,))

            items = cursor.fetchall()

            cursor.close()
            connection.close()

            window = tk.Toplevel(self.parent)
            window.title(f"Order #{order_id} Details")
            window.geometry("600x400")

            columns = (
                "Book Title", "Quantity",
                "Unit Price", "Subtotal"
            )

            tree = ttk.Treeview(
                window, columns=columns,
                show="headings"
            )

            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=130)

            tree.pack(fill="both", expand=True, padx=15, pady=15)

            for item in items:
                tree.insert("", "end", values=item)

    
    def update_status(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select an order."
            )
            return

        values = self.tree.item(selected[0], "values")
        order_id = values[0]
        current_status = values[4]

        if current_status == "Cancelled":
            messagebox.showwarning(
                "Order Cancelled",
                "A cancelled order cannot be changed."
            )
            return

        window = tk.Toplevel(self.parent)
        window.title("Update Order Status")
        window.geometry("350x200")
        window.transient(self.parent.winfo_toplevel())
        window.grab_set()

        tk.Label(
            window,
            text=f"Order #{order_id}",
            font=("Arial", 15, "bold")
        ).pack(pady=15)

        status_box = ttk.Combobox(
            window,
            values=[
                "Pending", "Processing",
                "Shipped", "Delivered", "Cancelled"
            ],
            state="readonly"
        )
        status_box.pack(pady=10)
        status_box.set(current_status)

        def save_status():
            new_status = status_box.get()

            if not new_status:
                messagebox.showwarning(
                    "Status Required",
                    "Please select a status."
                )
                return

            if new_status == current_status:
                window.destroy()
                return

            confirm = messagebox.askyesno(
                "Confirm Status Change",
                f"Change order #{order_id} to {new_status}?"
            )

            if not confirm:
                return

            connection = create_connection()

            if connection:
                cursor = connection.cursor()

                try:
                    cursor.execute("""
                        UPDATE Orders
                        SET order_status = %s
                        WHERE order_id = %s
                        AND order_status <> 'Cancelled'
                    """, (new_status, order_id))

                    connection.commit()

                    if cursor.rowcount == 0:
                        messagebox.showwarning(
                            "Update Failed",
                            "Order status could not be changed."
                        )
                        return

                    messagebox.showinfo(
                        "Success",
                        "Order status updated successfully!"
                    )

                    window.destroy()
                    self.load_orders()

                except Exception as e:
                    connection.rollback()
                    messagebox.showerror(
                        "Database Error", str(e)
                    )

                finally:
                    cursor.close()
                    connection.close()

        tk.Button(
            window,
            text="Save Status",
            command=save_status,
            bg="#198754",
            fg="white",
            padx=15,
            pady=5
        ).pack(pady=10)

