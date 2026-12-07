import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import hashlib
import csv
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt


# ============================================================
# DATABASE
# ============================================================

DB_NAME = "inventory_sales.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    # ---------------- USERS ----------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)

    # ---------------- PRODUCTS ----------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            reorder_level INTEGER NOT NULL,
            supplier_code TEXT
        )
    """)

    # ---------------- SALES ----------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id TEXT NOT NULL,
            product_name TEXT NOT NULL,
            customer_name TEXT NOT NULL DEFAULT '',
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            total REAL NOT NULL,
            sale_date TEXT NOT NULL,
            username TEXT
        )
    """)

    # --------------------------------------------------------
    # If old sales table exists without customer_name,
    # add the missing column.
    # --------------------------------------------------------

    try:

        cursor.execute(
            "ALTER TABLE sales ADD COLUMN customer_name TEXT DEFAULT ''"
        )

    except sqlite3.OperationalError:

        pass

    conn.commit()
    conn.close()


# ============================================================
# PASSWORD HASH
# ============================================================

def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ============================================================
# COLORS
# ============================================================

BG_COLOR = "#F4F7FB"
SIDEBAR_COLOR = "#172033"
PRIMARY_COLOR = "#2563EB"
SECONDARY_COLOR = "#0F766E"
SUCCESS_COLOR = "#16A34A"
DANGER_COLOR = "#DC2626"
WARNING_COLOR = "#D97706"
PURPLE_COLOR = "#7C3AED"

WHITE = "#FFFFFF"
TEXT_COLOR = "#1F2937"
LIGHT_TEXT = "#6B7280"
BORDER_COLOR = "#E5E7EB"


# ============================================================
# MAIN APPLICATION
# ============================================================

class InventoryApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "AI-Based Inventory Management & Sales System"
        )

        self.root.geometry("1250x750")

        self.root.minsize(
            1000,
            650
        )

        self.root.configure(
            bg=BG_COLOR
        )

        self.current_user = None

        self.style = ttk.Style()

        try:
            self.style.theme_use("clam")
        except:
            pass

        self.style.configure(
            "Treeview",
            rowheight=30,
            font=("Segoe UI", 10)
        )

        self.style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold")
        )

        create_database()

        self.login_window()

    # ========================================================
    # LOGIN WINDOW
    # ========================================================

    def login_window(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.geometry(
            "500x600"
        )

        frame = tk.Frame(
            self.root,
            bg=WHITE
        )

        frame.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            width=420,
            height=500
        )

        tk.Label(
            frame,
            text="📦",
            font=("Segoe UI", 42),
            bg=WHITE
        ).pack(
            pady=(25, 5)
        )

        tk.Label(
            frame,
            text="INVENTORY PRO",
            font=("Segoe UI", 24, "bold"),
            fg=PRIMARY_COLOR,
            bg=WHITE
        ).pack()

        tk.Label(
            frame,
            text="Inventory & Sales Management",
            font=("Segoe UI", 11),
            fg=LIGHT_TEXT,
            bg=WHITE
        ).pack(
            pady=(0, 25)
        )

        tk.Label(
            frame,
            text="Username",
            font=("Segoe UI", 10, "bold"),
            bg=WHITE,
            fg=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=45
        )

        self.login_username = tk.Entry(
            frame,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )

        self.login_username.pack(
            fill="x",
            padx=45,
            pady=(5, 15),
            ipady=8
        )

        tk.Label(
            frame,
            text="Password",
            font=("Segoe UI", 10, "bold"),
            bg=WHITE,
            fg=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=45
        )

        self.login_password = tk.Entry(
            frame,
            font=("Segoe UI", 12),
            show="*",
            relief="solid",
            bd=1
        )

        self.login_password.pack(
            fill="x",
            padx=45,
            pady=(5, 20),
            ipady=8
        )

        tk.Button(
            frame,
            text="LOGIN",
            command=self.login,
            bg=PRIMARY_COLOR,
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            fill="x",
            padx=45,
            ipady=10
        )

        tk.Button(
            frame,
            text="Create New Account",
            command=self.register_window,
            bg=WHITE,
            fg=PRIMARY_COLOR,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            pady=20
        )

    # ========================================================
    # REGISTER
    # ========================================================

    def register_window(self):

        register = tk.Toplevel(
            self.root
        )

        register.title(
            "Register Account"
        )

        register.geometry(
            "450x450"
        )

        register.configure(
            bg=WHITE
        )

        tk.Label(
            register,
            text="Create Account",
            font=("Segoe UI", 22, "bold"),
            fg=PRIMARY_COLOR,
            bg=WHITE
        ).pack(
            pady=30
        )

        tk.Label(
            register,
            text="Username",
            bg=WHITE,
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=50
        )

        username_entry = tk.Entry(
            register,
            font=("Segoe UI", 12)
        )

        username_entry.pack(
            fill="x",
            padx=50,
            pady=(5, 20),
            ipady=8
        )

        tk.Label(
            register,
            text="Password",
            bg=WHITE,
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=50
        )

        password_entry = tk.Entry(
            register,
            show="*",
            font=("Segoe UI", 12)
        )

        password_entry.pack(
            fill="x",
            padx=50,
            pady=(5, 20),
            ipady=8
        )

        def register_user():

            username = username_entry.get().strip()
            password = password_entry.get().strip()

            if not username or not password:

                messagebox.showwarning(
                    "Warning",
                    "Please enter username and password."
                )

                return

            conn = get_connection()
            cursor = conn.cursor()

            try:

                cursor.execute(
                    """
                    INSERT INTO users
                    (username, password)
                    VALUES (?, ?)
                    """,
                    (
                        username,
                        hash_password(password)
                    )
                )

                conn.commit()

                messagebox.showinfo(
                    "Success",
                    "Account created successfully."
                )

                register.destroy()

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    "Error",
                    "Username already exists."
                )

            finally:

                conn.close()

        tk.Button(
            register,
            text="REGISTER",
            command=register_user,
            bg=PRIMARY_COLOR,
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            fill="x",
            padx=50,
            ipady=10
        )

    # ========================================================
    # LOGIN
    # ========================================================

    def login(self):

        username = self.login_username.get().strip()
        password = self.login_password.get().strip()

        if not username or not password:

            messagebox.showwarning(
                "Warning",
                "Please enter username and password."
            )

            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT username
            FROM users
            WHERE username=? AND password=?
            """,
            (
                username,
                hash_password(password)
            )
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            self.current_user = user[0]

            self.dashboard()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )

    # ========================================================
    # LOGOUT
    # ========================================================

    def logout(self, window=None):

        if window is not None:

            try:
                window.destroy()
            except:
                pass

        self.current_user = None

        self.login_window()

    # ========================================================
    # DASHBOARD
    # ========================================================

    def dashboard(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.geometry(
            "1250x750"
        )

        # ---------------- SIDEBAR ----------------

        sidebar = tk.Frame(
            self.root,
            bg=SIDEBAR_COLOR,
            width=230
        )

        sidebar.pack(
            side="left",
            fill="y"
        )

        sidebar.pack_propagate(
            False
        )

        tk.Label(
            sidebar,
            text="📦",
            font=("Segoe UI", 35),
            bg=SIDEBAR_COLOR,
            fg=WHITE
        ).pack(
            pady=(30, 5)
        )

        tk.Label(
            sidebar,
            text="INVENTORY PRO",
            font=("Segoe UI", 17, "bold"),
            bg=SIDEBAR_COLOR,
            fg=WHITE
        ).pack()

        tk.Label(
            sidebar,
            text=f"Welcome, {self.current_user}",
            font=("Segoe UI", 9),
            bg=SIDEBAR_COLOR,
            fg="#CBD5E1"
        ).pack(
            pady=(5, 30)
        )

        self.sidebar_button(
            sidebar,
            "📦  Inventory",
            self.inventory_window
        )

        self.sidebar_button(
            sidebar,
            "💰  Sales",
            self.sales_window
        )

        self.sidebar_button(
            sidebar,
            "📊  Charts",
            self.chart_window
        )

        self.sidebar_button(
            sidebar,
            "📥  Export CSV",
            self.export_inventory
        )

        self.sidebar_button(
            sidebar,
            "📄  Report",
            self.report_window
        )

        tk.Button(
            sidebar,
            text="🚪  Logout",
            command=self.logout,
            bg=DANGER_COLOR,
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            side="bottom",
            fill="x",
            padx=20,
            pady=25,
            ipady=8
        )

        # ---------------- MAIN ----------------

        main = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        main.pack(
            side="left",
            fill="both",
            expand=True
        )

        tk.Label(
            main,
            text="Inventory & Sales Dashboard",
            font=("Segoe UI", 24, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=30,
            pady=(25, 5)
        )

        tk.Label(
            main,
            text="Monitor inventory, sales and stock levels",
            font=("Segoe UI", 10),
            bg=BG_COLOR,
            fg=LIGHT_TEXT
        ).pack(
            anchor="w",
            padx=30
        )

        # ---------------- CARDS ----------------

        cards = tk.Frame(
            main,
            bg=BG_COLOR
        )

        cards.pack(
            fill="x",
            padx=25,
            pady=25
        )

        for i in range(4):

            cards.columnconfigure(
                i,
                weight=1
            )

        self.dashboard_card(
            cards,
            0,
            "📦",
            "TOTAL PRODUCTS",
            str(self.get_total_products()),
            PRIMARY_COLOR
        )

        self.dashboard_card(
            cards,
            1,
            "📊",
            "TOTAL STOCK",
            str(self.get_total_stock()),
            SECONDARY_COLOR
        )

        self.dashboard_card(
            cards,
            2,
            "💰",
            "INVENTORY VALUE",
            f"₹{self.get_inventory_value():,.2f}",
            PURPLE_COLOR
        )

        self.dashboard_card(
            cards,
            3,
            "⚠",
            "LOW STOCK",
            str(self.get_low_stock_count()),
            DANGER_COLOR
        )

        # ---------------- LOWER AREA ----------------

        lower = tk.Frame(
            main,
            bg=BG_COLOR
        )

        lower.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 25)
        )

        # SALES SUMMARY

        sales_card = tk.Frame(
            lower,
            bg=WHITE,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1
        )

        sales_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        tk.Label(
            sales_card,
            text="💰 Sales Summary",
            font=("Segoe UI", 15, "bold"),
            bg=WHITE,
            fg=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        tk.Label(
            sales_card,
            text="Total Sales Revenue",
            font=("Segoe UI", 11),
            bg=WHITE,
            fg=LIGHT_TEXT
        ).pack(
            anchor="w",
            padx=20
        )

        tk.Label(
            sales_card,
            text=f"₹{self.get_total_sales():,.2f}",
            font=("Segoe UI", 24, "bold"),
            bg=WHITE,
            fg=SUCCESS_COLOR
        ).pack(
            anchor="w",
            padx=20,
            pady=5
        )

        tk.Button(
            sales_card,
            text="Open Sales",
            command=self.sales_window,
            bg=PRIMARY_COLOR,
            fg=WHITE,
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            cursor="hand2"
        ).pack(
            anchor="w",
            padx=20,
            pady=20,
            ipadx=15,
            ipady=6
        )

        # ---------------- AI CARD ----------------

        ai_card = tk.Frame(
            lower,
            bg=WHITE,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1
        )

        ai_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        tk.Label(
            ai_card,
            text="🤖 AI Stock Recommendation",
            font=("Segoe UI", 15, "bold"),
            bg=WHITE,
            fg=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        low_products = self.get_low_stock_products()

        if low_products:

            recommendation = (
                f"{len(low_products)} product(s) need attention.\n\n"
            )

            for product in low_products[:5]:

                suggested = max(
                    product[5] * 2 - product[3],
                    0
                )

                recommendation += (
                    f"• {product[1]} | "
                    f"Stock: {product[3]} | "
                    f"Reorder: {suggested}\n"
                )

        else:

            recommendation = (
                "✓ All products have sufficient stock."
            )

        tk.Label(
            ai_card,
            text=recommendation,
            justify="left",
            font=("Segoe UI", 10),
            bg=WHITE,
            fg=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=20
        )

    # ========================================================
    # SIDEBAR BUTTON
    # ========================================================

    def sidebar_button(
        self,
        parent,
        text,
        command
    ):

        tk.Button(
            parent,
            text=text,
            command=command,
            bg=SIDEBAR_COLOR,
            fg=WHITE,
            activebackground=PRIMARY_COLOR,
            activeforeground=WHITE,
            font=("Segoe UI", 11),
            relief="flat",
            anchor="w",
            padx=25,
            cursor="hand2"
        ).pack(
            fill="x",
            pady=3,
            ipady=8
        )

    # ========================================================
    # DASHBOARD CARD
    # ========================================================

    def dashboard_card(
        self,
        parent,
        column,
        icon,
        title,
        value,
        color
    ):

        card = tk.Frame(
            parent,
            bg=WHITE,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=column,
            padx=7,
            sticky="nsew"
        )

        tk.Label(
            card,
            text=icon,
            font=("Segoe UI", 24),
            bg=WHITE,
            fg=color
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 0)
        )

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 9, "bold"),
            bg=WHITE,
            fg=LIGHT_TEXT
        ).pack(
            anchor="w",
            padx=20
        )

        tk.Label(
            card,
            text=value,
            font=("Segoe UI", 20, "bold"),
            bg=WHITE,
            fg=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=20,
            pady=(2, 15)
        )

    # ========================================================
    # INVENTORY WINDOW
    # ========================================================

    def inventory_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Inventory Management"
        )

        window.geometry(
            "1200x720"
        )

        window.minsize(
            1000,
            600
        )

        window.configure(
            bg=BG_COLOR
        )

        # ---------------- TITLE ----------------

        title_frame = tk.Frame(
            window,
            bg=BG_COLOR
        )

        title_frame.pack(
            fill="x",
            padx=25,
            pady=15
        )

        tk.Label(
            title_frame,
            text="📦 Inventory Management",
            font=("Segoe UI", 22, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(
            side="left"
        )

        tk.Button(
            title_frame,
            text="🚪 Logout",
            command=lambda: self.logout(window),
            bg=DANGER_COLOR,
            fg=WHITE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            side="right",
            ipadx=15,
            ipady=6
        )

        # ---------------- FORM ----------------

        form = tk.Frame(
            window,
            bg=WHITE
        )

        form.pack(
            fill="x",
            padx=25,
            pady=5
        )

        labels = [
            "Product ID",
            "Product Name",
            "Category",
            "Quantity",
            "Price",
            "Reorder Level",
            "Supplier Code"
        ]

        entries = {}

        for i, label in enumerate(labels):

            row = i // 4
            col = i % 4

            tk.Label(
                form,
                text=label,
                bg=WHITE,
                fg=TEXT_COLOR,
                font=("Segoe UI", 9, "bold")
            ).grid(
                row=row * 2,
                column=col,
                padx=10,
                pady=(12, 3),
                sticky="w"
            )

            entry = tk.Entry(
                form,
                font=("Segoe UI", 10)
            )

            entry.grid(
                row=row * 2 + 1,
                column=col,
                padx=10,
                pady=(0, 10),
                sticky="ew"
            )

            entries[label] = entry

        for i in range(4):

            form.columnconfigure(
                i,
                weight=1
            )

        # ---------------- BUTTONS ----------------

        buttons = tk.Frame(
            window,
            bg=BG_COLOR
        )

        buttons.pack(
            fill="x",
            padx=25,
            pady=8
        )

        def clear():

            for entry in entries.values():
                entry.delete(
                    0,
                    tk.END
                )

        def add_product():

            try:

                product_id = entries[
                    "Product ID"
                ].get().strip()

                product_name = entries[
                    "Product Name"
                ].get().strip()

                category = entries[
                    "Category"
                ].get().strip()

                quantity = int(
                    entries[
                        "Quantity"
                    ].get()
                )

                price = float(
                    entries[
                        "Price"
                    ].get()
                )

                reorder = int(
                    entries[
                        "Reorder Level"
                    ].get()
                )

                supplier = entries[
                    "Supplier Code"
                ].get().strip()

                if (
                    not product_id
                    or not product_name
                    or not category
                ):

                    raise ValueError

                if quantity < 0 or price < 0 or reorder < 0:

                    raise ValueError

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute(
                    """
                    INSERT INTO products
                    (
                        product_id,
                        product_name,
                        category,
                        quantity,
                        price,
                        reorder_level,
                        supplier_code
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        product_id,
                        product_name,
                        category,
                        quantity,
                        price,
                        reorder,
                        supplier
                    )
                )

                conn.commit()
                conn.close()

                messagebox.showinfo(
                    "Success",
                    "Product added successfully."
                )

                clear()
                load_data()

            except ValueError:

                messagebox.showerror(
                    "Error",
                    "Please enter valid product details."
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    "Error",
                    "Product ID already exists."
                )

        def update_product():

            try:

                product_id = entries[
                    "Product ID"
                ].get().strip()

                if not product_id:

                    messagebox.showwarning(
                        "Warning",
                        "Enter Product ID."
                    )

                    return

                values = (
                    entries[
                        "Product Name"
                    ].get().strip(),

                    entries[
                        "Category"
                    ].get().strip(),

                    int(
                        entries[
                            "Quantity"
                        ].get()
                    ),

                    float(
                        entries[
                            "Price"
                        ].get()
                    ),

                    int(
                        entries[
                            "Reorder Level"
                        ].get()
                    ),

                    entries[
                        "Supplier Code"
                    ].get().strip(),

                    product_id
                )

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute(
                    """
                    UPDATE products

                    SET product_name=?,
                        category=?,
                        quantity=?,
                        price=?,
                        reorder_level=?,
                        supplier_code=?

                    WHERE product_id=?
                    """,
                    values
                )

                conn.commit()
                conn.close()

                messagebox.showinfo(
                    "Success",
                    "Product updated successfully."
                )

                load_data()

            except ValueError:

                messagebox.showerror(
                    "Error",
                    "Enter valid values."
                )

        def delete_product():

            selected = tree.selection()

            if not selected:

                messagebox.showwarning(
                    "Warning",
                    "Select a product first."
                )

                return

            values = tree.item(
                selected[0]
            )["values"]

            product_id = values[0]

            answer = messagebox.askyesno(
                "Confirm Delete",
                "Delete selected product?"
            )

            if answer:

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute(
                    """
                    DELETE FROM products
                    WHERE product_id=?
                    """,
                    (product_id,)
                )

                conn.commit()
                conn.close()

                clear()
                load_data()

        def check_stock():

            selected = tree.selection()

            if not selected:

                messagebox.showwarning(
                    "Warning",
                    "Select a product."
                )

                return

            values = tree.item(
                selected[0]
            )["values"]

            name = values[1]
            quantity = int(values[3])
            reorder = int(values[5])

            if quantity <= reorder:

                suggested = max(
                    reorder * 2 - quantity,
                    0
                )

                messagebox.showwarning(
                    "AI Stock Recommendation",
                    f"Product: {name}\n\n"
                    f"Current Stock: {quantity}\n"
                    f"Reorder Level: {reorder}\n"
                    f"Status: LOW STOCK\n\n"
                    f"Suggested Reorder: {suggested}"
                )

            else:

                messagebox.showinfo(
                    "Stock Status",
                    f"Product: {name}\n\n"
                    f"Current Stock: {quantity}\n"
                    f"Reorder Level: {reorder}\n"
                    f"Status: SUFFICIENT STOCK"
                )

        tk.Button(
            buttons,
            text="➕ Add Product",
            command=add_product,
            bg=PRIMARY_COLOR,
            fg=WHITE,
            relief="flat",
            cursor="hand2"
        ).pack(
            side="left",
            padx=5,
            ipadx=10,
            ipady=6
        )

        tk.Button(
            buttons,
            text="✏ Update",
            command=update_product,
            bg=SECONDARY_COLOR,
            fg=WHITE,
            relief="flat",
            cursor="hand2"
        ).pack(
            side="left",
            padx=5,
            ipadx=10,
            ipady=6
        )

        tk.Button(
            buttons,
            text="🗑 Delete",
            command=delete_product,
            bg=DANGER_COLOR,
            fg=WHITE,
            relief="flat",
            cursor="hand2"
        ).pack(
            side="left",
            padx=5,
            ipadx=10,
            ipady=6
        )

        tk.Button(
            buttons,
            text="🤖 Check Stock",
            command=check_stock,
            bg=WARNING_COLOR,
            fg=WHITE,
            relief="flat",
            cursor="hand2"
        ).pack(
            side="left",
            padx=5,
            ipadx=10,
            ipady=6
        )

        tk.Button(
            buttons,
            text="Clear",
            command=clear,
            bg="#64748B",
            fg=WHITE,
            relief="flat"
        ).pack(
            side="left",
            padx=5,
            ipadx=10,
            ipady=6
        )

        # ---------------- SEARCH ----------------

        search_frame = tk.Frame(
            window,
            bg=BG_COLOR
        )

        search_frame.pack(
            fill="x",
            padx=25,
            pady=8
        )

        tk.Label(
            search_frame,
            text="Search:",
            bg=BG_COLOR,
            font=("Segoe UI", 10, "bold")
        ).pack(
            side="left"
        )

        search_entry = tk.Entry(
            search_frame,
            font=("Segoe UI", 10),
            width=40
        )

        search_entry.pack(
            side="left",
            padx=10,
            ipady=5
        )

        # ---------------- TABLE FRAME ----------------

        table_frame = tk.Frame(
            window,
            bg=WHITE
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        columns = (
            "ID",
            "Name",
            "Category",
            "Quantity",
            "Price",
            "Reorder",
            "Supplier",
            "Status",
            "Suggested"
        )

        # VERTICAL SCROLLBAR

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical"
        )

        vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        # HORIZONTAL SCROLLBAR

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal"
        )

        horizontal_scrollbar.pack(
            side="bottom",
            fill="x"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            xscrollcommand=horizontal_scrollbar.set,
            yscrollcommand=vertical_scrollbar.set
        )

        headings = {
            "ID": "Product ID",
            "Name": "Product Name",
            "Category": "Category",
            "Quantity": "Quantity",
            "Price": "Price",
            "Reorder": "Reorder Level",
            "Supplier": "Supplier Code",
            "Status": "Stock Status",
            "Suggested": "Suggested Reorder"
        }

        widths = {
            "ID": 110,
            "Name": 180,
            "Category": 130,
            "Quantity": 100,
            "Price": 120,
            "Reorder": 120,
            "Supplier": 130,
            "Status": 150,
            "Suggested": 150
        }

        for column in columns:

            tree.heading(
                column,
                text=headings[column]
            )

            tree.column(
                column,
                width=widths[column],
                minwidth=90,
                anchor="center"
            )

        tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Make the sales Treeview available to delete_sale().

        vertical_scrollbar.config(
            command=tree.yview
        )

        horizontal_scrollbar.config(
            command=tree.xview
        )

        tree.tag_configure(
            "low",
            background="#FEE2E2"
        )

        tree.tag_configure(
            "good",
            background="#DCFCE7"
        )

        # ---------------- LOAD DATA ----------------

        def load_data():

            for item in tree.get_children():

                tree.delete(
                    item
                )

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT *
                FROM products
                ORDER BY product_id
                """
            )

            rows = cursor.fetchall()

            conn.close()

            for row in rows:

                quantity = row[3]
                reorder = row[5]

                if quantity <= reorder:

                    status = "LOW STOCK"

                    suggested = max(
                        reorder * 2 - quantity,
                        0
                    )

                    tag = "low"

                else:

                    status = "SUFFICIENT"

                    suggested = 0

                    tag = "good"

                tree.insert(
                    "",
                    "end",
                    values=(
                        row[0],
                        row[1],
                        row[2],
                        row[3],
                        f"₹{row[4]:,.2f}",
                        row[5],
                        row[6],
                        status,
                        suggested
                    ),
                    tags=(tag,)
                )

        # ---------------- SELECT PRODUCT ----------------

        def select_product(event):

            selected = tree.selection()

            if not selected:
                return

            values = tree.item(
                selected[0]
            )["values"]

            clear()

            entries[
                "Product ID"
            ].insert(
                0,
                values[0]
            )

            entries[
                "Product Name"
            ].insert(
                0,
                values[1]
            )

            entries[
                "Category"
            ].insert(
                0,
                values[2]
            )

            entries[
                "Quantity"
            ].insert(
                0,
                values[3]
            )

            price = str(
                values[4]
            ).replace(
                "₹",
                ""
            ).replace(
                ",",
                ""
            )

            entries[
                "Price"
            ].insert(
                0,
                price
            )

            entries[
                "Reorder Level"
            ].insert(
                0,
                values[5]
            )

            entries[
                "Supplier Code"
            ].insert(
                0,
                values[6]
            )

        tree.bind(
            "<<TreeviewSelect>>",
            select_product
        )

        # ---------------- SEARCH ----------------

        def search(event=None):

            keyword = search_entry.get().strip()

            for item in tree.get_children():

                tree.delete(
                    item
                )

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT *
                FROM products

                WHERE product_id LIKE ?
                OR product_name LIKE ?
                OR category LIKE ?
                OR supplier_code LIKE ?

                ORDER BY product_id
                """,
                (
                    f"%{keyword}%",
                    f"%{keyword}%",
                    f"%{keyword}%",
                    f"%{keyword}%"
                )
            )

            rows = cursor.fetchall()

            conn.close()

            for row in rows:

                quantity = row[3]
                reorder = row[5]

                if quantity <= reorder:

                    status = "LOW STOCK"

                    suggested = max(
                        reorder * 2 - quantity,
                        0
                    )

                    tag = "low"

                else:

                    status = "SUFFICIENT"

                    suggested = 0

                    tag = "good"

                tree.insert(
                    "",
                    "end",
                    values=(
                        row[0],
                        row[1],
                        row[2],
                        row[3],
                        f"₹{row[4]:,.2f}",
                        row[5],
                        row[6],
                        status,
                        suggested
                    ),
                    tags=(tag,)
                )

        search_entry.bind(
            "<KeyRelease>",
            search
        )

        load_data()

    # ========================================================
    # SALES WINDOW
    # ========================================================

    def sales_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Sales Management"
        )

        window.geometry(
            "1150x700"
        )

        window.minsize(
            950,
            600
        )

        window.configure(
            bg=BG_COLOR
        )

        # ---------------- TITLE ----------------

        title_frame = tk.Frame(
            window,
            bg=BG_COLOR
        )

        title_frame.pack(
            fill="x",
            padx=25,
            pady=15
        )

        tk.Label(
            title_frame,
            text="💰 Sales Management",
            font=("Segoe UI", 22, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(
            side="left"
        )

        tk.Button(
            title_frame,
            text="🚪 Logout",
            command=lambda: self.logout(window),
            bg=DANGER_COLOR,
            fg=WHITE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            side="right",
            ipadx=15,
            ipady=6
        )

        # ---------------- FORM ----------------

        form = tk.Frame(
            window,
            bg=WHITE
        )

        form.pack(
            fill="x",
            padx=25,
            pady=5
        )

        # CUSTOMER NAME

        tk.Label(
            form,
            text="Customer Name",
            bg=WHITE,
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        customer_name_entry = tk.Entry(
            form,
            font=("Segoe UI", 11)
        )

        customer_name_entry.grid(
            row=1,
            column=0,
            padx=15,
            pady=(0, 15),
            ipady=7
        )

        # PRODUCT ID

        tk.Label(
            form,
            text="Product ID",
            bg=WHITE,
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=1,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        product_id_entry = tk.Entry(
            form,
            font=("Segoe UI", 11)
        )

        product_id_entry.grid(
            row=1,
            column=1,
            padx=15,
            pady=(0, 15),
            ipady=7
        )

        # QUANTITY

        tk.Label(
            form,
            text="Quantity",
            bg=WHITE,
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=2,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        quantity_entry = tk.Entry(
            form,
            font=("Segoe UI", 11)
        )

        quantity_entry.grid(
            row=1,
            column=2,
            padx=15,
            pady=(0, 15),
            ipady=7
        )

        # PRICE

        tk.Label(
            form,
            text="Price",
            bg=WHITE,
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=3,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        price_label = tk.Label(
            form,
            text="₹0.00",
            bg=WHITE,
            fg=PRIMARY_COLOR,
            font=("Segoe UI", 13, "bold")
        )

        price_label.grid(
            row=1,
            column=3,
            padx=15,
            pady=(0, 15)
        )

        # ---------------- FIND PRODUCT ----------------

        def get_product():

            product_id = product_id_entry.get().strip()

            if not product_id:

                messagebox.showwarning(
                    "Warning",
                    "Enter Product ID."
                )

                return

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT
                    product_name,
                    price,
                    quantity
                FROM products
                WHERE product_id=?
                """,
                (product_id,)
            )

            product = cursor.fetchone()

            conn.close()

            if product:

                price_label.config(
                    text=f"₹{product[1]:,.2f}"
                )

                messagebox.showinfo(
                    "Product Found",
                    f"Product: {product[0]}\n"
                    f"Available Stock: {product[2]}\n"
                    f"Price: ₹{product[1]:,.2f}"
                )

            else:

                price_label.config(
                    text="₹0.00"
                )

                messagebox.showerror(
                    "Error",
                    "Product not found."
                )

        tk.Button(
            form,
            text="🔎 Find Product",
            command=get_product,
            bg=PRIMARY_COLOR,
            fg=WHITE,
            relief="flat",
            cursor="hand2"
        ).grid(
            row=1,
            column=4,
            padx=10,
            pady=15,
            ipadx=10,
            ipady=5
        )

        # ---------------- RECORD SALE ----------------

        def record_sale():

            customer_name = customer_name_entry.get().strip()

            product_id = product_id_entry.get().strip()

            if not customer_name:

                messagebox.showwarning(
                    "Customer Name",
                    "Please enter customer name."
                )

                return

            if not product_id:

                messagebox.showwarning(
                    "Product",
                    "Please enter Product ID."
                )

                return

            try:

                sale_quantity = int(
                    quantity_entry.get()
                )

            except ValueError:

                messagebox.showerror(
                    "Error",
                    "Enter a valid quantity."
                )

                return

            if sale_quantity <= 0:

                messagebox.showwarning(
                    "Warning",
                    "Quantity must be greater than zero."
                )

                return

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT
                    product_name,
                    quantity,
                    price
                FROM products
                WHERE product_id=?
                """,
                (product_id,)
            )

            product = cursor.fetchone()

            if not product:

                conn.close()

                messagebox.showerror(
                    "Error",
                    "Product not found."
                )

                return

            product_name = product[0]
            stock = product[1]
            price = product[2]

            if sale_quantity > stock:

                conn.close()

                messagebox.showerror(
                    "Insufficient Stock",
                    f"Available Stock: {stock}\n"
                    f"Requested Quantity: {sale_quantity}"
                )

                return

            total = (
                sale_quantity * price
            )

            new_stock = (
                stock - sale_quantity
            )

            sale_date = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            # INSERT SALE

            cursor.execute(
                """
                INSERT INTO sales
                (
                    product_id,
                    product_name,
                    customer_name,
                    quantity,
                    price,
                    total,
                    sale_date,
                    username
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    product_id,
                    product_name,
                    customer_name,
                    sale_quantity,
                    price,
                    total,
                    sale_date,
                    self.current_user
                )
            )

            # UPDATE STOCK

            cursor.execute(
                """
                UPDATE products
                SET quantity=?
                WHERE product_id=?
                """,
                (
                    new_stock,
                    product_id
                )
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Sale Successful",
                f"Customer: {customer_name}\n"
                f"Product: {product_name}\n"
                f"Quantity: {sale_quantity}\n"
                f"Total: ₹{total:,.2f}\n"
                f"Remaining Stock: {new_stock}\n"
                f"Recorded By: {self.current_user}"
            )

            customer_name_entry.delete(
                0,
                tk.END
            )

            product_id_entry.delete(
                0,
                tk.END
            )

            quantity_entry.delete(
                0,
                tk.END
            )

            price_label.config(
                text="₹0.00"
            )

            load_sales()

        tk.Button(
            form,
            text="💰 Record Sale",
            command=record_sale,
            bg=SUCCESS_COLOR,
            fg=WHITE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).grid(
            row=1,
            column=5,
            padx=10,
            pady=15,
            ipadx=10,
            ipady=5
        )

        # ---------------- SALES TABLE ----------------

        table_frame = tk.Frame(
            window,
            bg=WHITE
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        columns = (
            "Sale ID",
            "Customer",
            "Product ID",
            "Product",
            "Quantity",
            "Price",
            "Total",
            "Date",
            "User"
        )

        # VERTICAL SCROLLBAR

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical"
        )

        vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        # HORIZONTAL SCROLLBAR

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal"
        )

        horizontal_scrollbar.pack(
            side="bottom",
            fill="x"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            xscrollcommand=horizontal_scrollbar.set,
            yscrollcommand=vertical_scrollbar.set
        )

        widths = {
            "Sale ID": 80,
            "Customer": 160,
            "Product ID": 110,
            "Product": 180,
            "Quantity": 100,
            "Price": 120,
            "Total": 130,
            "Date": 170,
            "User": 120
        }

        for column in columns:

            tree.heading(
                column,
                text=column
            )

            tree.column(
                column,
                width=widths[column],
                minwidth=90,
                anchor="center"
            )

        tree.pack(
            side="left",
            fill="both",
            expand=True
        )
        # Make the sales Treeview available to delete_sale().
        self.sales_tree = tree


        vertical_scrollbar.config(
            command=tree.yview
        )

        horizontal_scrollbar.config(
            command=tree.xview
        )

        # ---------------- LOAD SALES ----------------

        def load_sales():

            for item in tree.get_children():

                tree.delete(
                    item
                )

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT
                    sale_id,
                    customer_name,
                    product_id,
                    product_name,
                    quantity,
                    price,
                    total,
                    sale_date,
                    username

                FROM sales

                ORDER BY sale_id ASC
                """
            )

            rows = cursor.fetchall()

            conn.close()

            for row in rows:

                tree.insert(
                    "",
                    "end",
                    values=(
                        row[0],
                        row[1],
                        row[2],
                        row[3],
                        row[4],
                        f"₹{row[5]:,.2f}",
                        f"₹{row[6]:,.2f}",
                        row[7],
                        row[8]
                    )
                )

        # Make the local load function available to delete_sale().
        self.load_sales = load_sales

        # ---------------- DELETE SALE BUTTON ----------------
        delete_frame = tk.Frame(window, bg=BG_COLOR)
        delete_frame.pack(fill="x", padx=25, pady=(0, 15))

        tk.Button(
            delete_frame,
            text="🗑 Delete Selected Sale",
            command=self.delete_sale,
            bg=DANGER_COLOR,
            fg=WHITE,
            activebackground="#B91C1C",
            activeforeground=WHITE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            side="left",
            padx=5,
            ipadx=12,
            ipady=7
        )

        tk.Button(
            delete_frame,
            text="📥 Export Sales CSV",
            command=self.export_sales,
            bg=PRIMARY_COLOR,
            fg=WHITE,
            activebackground=PRIMARY_COLOR,
            activeforeground=WHITE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(
            side="left",
            padx=5,
            ipadx=12,
            ipady=7
        )

        load_sales()
    def delete_sale(self):
      """Delete selected sale, restore stock, and renumber Sale IDs."""
      selected = self.sales_tree.selection()

      if not selected:
        messagebox.showwarning(
            "Select Sale",
            "Please select a sale to delete."
        )
        return

      values = self.sales_tree.item(selected[0], "values")

      sale_id = values[0]
      customer_name = values[1]
      product_id = values[2]
      product_name = values[3]
      sold_quantity = int(values[4])

      confirm = messagebox.askyesno(
        "Delete Sale",
        f"Are you sure you want to delete this sale?\n\n"
        f"Sale ID: {sale_id}\n"
        f"Customer: {customer_name}\n"
        f"Product: {product_name}\n"
        f"Quantity: {sold_quantity}\n\n"
        f"The stock will be restored."
      )

      if not confirm:
          return

      conn = None

      try:
          conn = get_connection()
          cursor = conn.cursor()

         # 1. Get the actual sale record
          cursor.execute(
            """
            SELECT product_id, quantity
            FROM sales
            WHERE sale_id = ?
            """,
            (sale_id,)
         )

          sale = cursor.fetchone()

          if sale is None:
            messagebox.showerror(
                "Error",
                "Sale record not found."
            )
            return

          product_id = sale[0]
          sold_quantity = int(sale[1])

         # 2. Restore the product stock
          cursor.execute(
            """
            UPDATE products
            SET quantity = quantity + ?
            WHERE product_id = ?
            """,
            (sold_quantity, product_id)
         )

          if cursor.rowcount == 0:
            conn.rollback()

            messagebox.showerror(
                "Error",
                "Product not found. Sale was not deleted."
            )
            return

          # 3. Delete the sale
          cursor.execute(
            """
            DELETE FROM sales
            WHERE sale_id = ?
            """,
            (sale_id,)
         )

          if cursor.rowcount == 0:
            conn.rollback()

            messagebox.showerror(
                "Error",
                "Sale was not deleted."
            )
            return

          # ------------------------------------------------
          # 4. RENumber all remaining Sale IDs
          # ------------------------------------------------

          cursor.execute(
            """
            SELECT sale_id
            FROM sales
            ORDER BY sale_id ASC
            """
         )

          remaining_sales = cursor.fetchall()

          # Temporarily use negative IDs
          # to avoid UNIQUE constraint conflicts
          for old_id, in remaining_sales:
            cursor.execute(
                """
                UPDATE sales
                SET sale_id = ?
                WHERE sale_id = ?
                """,
                (-old_id, old_id)
            )

          # Now assign 1, 2, 3, 4...
          for new_id, (old_id,) in enumerate(
            remaining_sales,
            start=1
         ):
            cursor.execute(
                """
                UPDATE sales
                SET sale_id = ?
                WHERE sale_id = ?
                """,
                (new_id, -old_id)
            )

         # 5. Save changes
          conn.commit()

         # 6. Refresh sales table
          self.load_sales()

          messagebox.showinfo(
            "Sale Deleted",
            f"Sale deleted successfully.\n\n"
            f"Product: {product_name}\n"
            f"Restored Quantity: {sold_quantity}\n\n"
            f"Sale IDs have been renumbered."
         )
      except sqlite3.Error as e:

          if conn is not None:
            conn.rollback()

          messagebox.showerror(
            "Database Error",
            f"Could not delete the sale.\n\n{e}"
         )

      finally:

        if conn is not None:
            conn.close()

    # ========================================================
    # CHART WINDOW
    # ========================================================

    def chart_window(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT
                category,
                SUM(quantity)

            FROM products

            GROUP BY category
            """
        )

        category_data = cursor.fetchall()

        cursor.execute(
            """
            SELECT
                product_name,
                quantity

            FROM products

            WHERE quantity <= reorder_level

            ORDER BY quantity
            """
        )

        low_stock_data = cursor.fetchall()

        conn.close()

        if not category_data:

            messagebox.showinfo(
                "Charts",
                "No inventory data available."
            )

            return

        categories = [
            row[0]
            for row in category_data
        ]

        quantities = [
            row[1]
            for row in category_data
        ]

        plt.figure(
            figsize=(10, 6)
        )

        plt.bar(
            categories,
            quantities
        )

        plt.title(
            "Stock Quantity by Category"
        )

        plt.xlabel(
            "Category"
        )

        plt.ylabel(
            "Quantity"
        )

        plt.xticks(
            rotation=30
        )

        plt.tight_layout()

        plt.show()

        if low_stock_data:

            names = [
                row[0]
                for row in low_stock_data
            ]

            stocks = [
                row[1]
                for row in low_stock_data
            ]

            plt.figure(
                figsize=(10, 6)
            )

            plt.barh(
                names,
                stocks
            )

            plt.title(
                "Low Stock Products"
            )

            plt.xlabel(
                "Quantity"
            )

            plt.ylabel(
                "Product"
            )

            plt.tight_layout()

            plt.show()

    # ========================================================
    # EXPORT INVENTORY CSV
    # ========================================================

    def export_inventory(self):

        try:
            conn = get_connection()

            df = pd.read_sql_query(
                """
                SELECT
                    product_id AS "Product ID",
                    product_name AS "Product Name",
                    category AS "Category",
                    quantity AS "Quantity",
                    price AS "Price",
                    reorder_level AS "Reorder Level",
                    supplier_code AS "Supplier Code"
                FROM products
                ORDER BY product_id
                """,
                conn
            )
            conn.close()

            if df.empty:
                messagebox.showwarning(
                    "Export Inventory",
                    "There is no inventory data to export."
                )
                return

            df["Stock Status"] = df.apply(
                lambda row: "LOW STOCK"
                if row["Quantity"] <= row["Reorder Level"]
                else "SUFFICIENT STOCK",
                axis=1
            )

            df["Suggested Reorder"] = df.apply(
                lambda row: max(
                    row["Reorder Level"] * 2 - row["Quantity"],
                    0
                ) if row["Quantity"] <= row["Reorder Level"] else 0,
                axis=1
            )

            df["Inventory Value"] = (
                df["Quantity"] * df["Price"]
            )

            file_path = filedialog.asksaveasfilename(
                title="Save Inventory CSV",
                defaultextension=".csv",
                initialfile="inventory_report.csv",
                filetypes=[
                    ("CSV Files", "*.csv"),
                    ("All Files", "*.*")
                ]
            )

            if not file_path:
                return

            df.to_csv(
                file_path,
                index=False,
                encoding="utf-8-sig"
            )

            messagebox.showinfo(
                "Export Complete",
                "Inventory CSV saved successfully!\n\n"
                f"Location:\n{file_path}"
            )

        except Exception as e:
            messagebox.showerror(
                "Export Error",
                f"Could not export inventory data.\n\n{e}"
            )

    # ========================================================
    # EXPORT SALES CSV
    # ========================================================

    def export_sales(self):

        try:
            conn = get_connection()

            df = pd.read_sql_query(
                """
                SELECT
                    sale_id AS "Sale ID",
                    customer_name AS "Customer Name",
                    product_id AS "Product ID",
                    product_name AS "Product Name",
                    quantity AS "Quantity",
                    price AS "Price",
                    total AS "Total",
                    sale_date AS "Sale Date",
                    username AS "User"
                FROM sales
                ORDER BY sale_id ASC
                """,
                conn
            )
            conn.close()

            if df.empty:
                messagebox.showwarning(
                    "Export Sales",
                    "There is no sales data to export."
                )
                return

            file_path = filedialog.asksaveasfilename(
                title="Save Sales CSV",
                defaultextension=".csv",
                initialfile="sales_report.csv",
                filetypes=[
                    ("CSV Files", "*.csv"),
                    ("All Files", "*.*")
                ]
            )

            if not file_path:
                return

            df.to_csv(
                file_path,
                index=False,
                encoding="utf-8-sig"
            )

            messagebox.showinfo(
                "Export Complete",
                "Sales CSV saved successfully!\n\n"
                f"Location:\n{file_path}"
            )

        except Exception as e:
            messagebox.showerror(
                "Export Error",
                f"Could not export sales data.\n\n{e}"
            )

    # ========================================================
    # REPORT
    # ========================================================

    def report_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Inventory & Sales Report"
        )

        window.geometry(
            "850x650"
        )

        text = tk.Text(
            window,
            font=("Consolas", 11),
            padx=20,
            pady=20
        )

        text.pack(
            fill="both",
            expand=True
        )

        report = ""

        report += "=" * 70 + "\n"

        report += (
            "       AI INVENTORY & SALES MANAGEMENT REPORT\n"
        )

        report += "=" * 70 + "\n\n"

        report += (
            f"Generated: {datetime.now()}\n"
        )

        report += (
            f"Logged-in User: {self.current_user}\n\n"
        )

        report += "INVENTORY SUMMARY\n"

        report += "-" * 70 + "\n"

        report += (
            f"Total Products     : "
            f"{self.get_total_products()}\n"
        )

        report += (
            f"Total Stock        : "
            f"{self.get_total_stock()}\n"
        )

        report += (
            f"Inventory Value    : "
            f"₹{self.get_inventory_value():,.2f}\n"
        )

        report += (
            f"Low Stock Products : "
            f"{self.get_low_stock_count()}\n\n"
        )

        report += "SALES SUMMARY\n"

        report += "-" * 70 + "\n"

        report += (
            f"Total Sales Revenue: "
            f"₹{self.get_total_sales():,.2f}\n\n"
        )

        report += "LOW STOCK PRODUCTS\n"

        report += "-" * 70 + "\n"

        products = self.get_low_stock_products()

        if products:

            for product in products:

                suggested = max(
                    product[5] * 2 - product[3],
                    0
                )

                report += (
                    f"{product[0]} | "
                    f"{product[1]} | "
                    f"Stock: {product[3]} | "
                    f"Suggested Reorder: "
                    f"{suggested}\n"
                )

        else:

            report += (
                "No low-stock products.\n"
            )

        report += "\n"

        report += "=" * 70

        text.insert(
            tk.END,
            report
        )

    # ========================================================
    # DATABASE FUNCTIONS
    # ========================================================

    def get_total_products(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM products"
        )

        value = cursor.fetchone()[0]

        conn.close()

        return value

    def get_total_stock(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT COALESCE(
                SUM(quantity),
                0
            )

            FROM products
            """
        )

        value = cursor.fetchone()[0]

        conn.close()

        return value

    def get_inventory_value(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT COALESCE(
                SUM(quantity * price),
                0
            )

            FROM products
            """
        )

        value = cursor.fetchone()[0]

        conn.close()

        return value

    def get_total_sales(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT COALESCE(
                SUM(total),
                0
            )

            FROM sales
            """
        )

        value = cursor.fetchone()[0]

        conn.close()

        return value

    def get_low_stock_count(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)

            FROM products

            WHERE quantity <= reorder_level
            """
        )

        value = cursor.fetchone()[0]

        conn.close()

        return value

    def get_low_stock_products(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *

            FROM products

            WHERE quantity <= reorder_level

            ORDER BY quantity
            """
        )

        rows = cursor.fetchall()

        conn.close()

        return rows


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = InventoryApp(
        root
    )

    root.mainloop()
