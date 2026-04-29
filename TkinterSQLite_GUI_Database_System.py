import tkinter as tk
from tkinter import messagebox
import sqlite3

# Database setup
conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    description TEXT,
                    quantity INTEGER,
                    price REAL)''')
conn.commit()

# Functions
def add_product():
    name = name_entry.get()
    desc = desc_entry.get()
    qty = qty_entry.get()
    price = price_entry.get()

    if name and qty.isdigit() and price.replace('.', '', 1).isdigit():
        cursor.execute("INSERT INTO products (name, description, quantity, price) VALUES (?, ?, ?, ?)",
                       (name, desc, int(qty), float(price)))
        conn.commit()
        messagebox.showinfo("Success", "Product added!")
        view_products()
        clear_entries()
    else:
        messagebox.showwarning("Invalid Input", "Please enter valid product details.")

def view_products():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    display.delete(1.0, tk.END)
    for product in products:
        display.insert(tk.END, f"ID: {product[0]} | Name: {product[1]} | Desc: {product[2]} | Qty: {product[3]} | Price: R{product[4]:.2f}\n")

def clear_entries():
    name_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)

def delete_product():
    try:
        selected_line = display.get("sel.first linestart", "sel.last linestart")
        product_id = int(selected_line.split(":")[1].split("|")[0].strip())
        cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        conn.commit()
        messagebox.showinfo("Success", "Product deleted!")
        view_products()
    except:
        messagebox.showwarning("Selection Error", "Select a product from the list to delete.")

# Main application
root = tk.Tk()
root.title("Simple Inventory Management")


tk.Label(root, text="Name").grid(row=0, column=0)
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1)

tk.Label(root, text="Description").grid(row=1, column=0)
desc_entry = tk.Entry(root)
desc_entry.grid(row=1, column=1)

tk.Label(root, text="Quantity").grid(row=2, column=0)
qty_entry = tk.Entry(root)
qty_entry.grid(row=2, column=1)

tk.Label(root, text="Price").grid(row=3, column=0)
price_entry = tk.Entry(root)
price_entry.grid(row=3, column=1)


tk.Button(root, text="Add Product", command=add_product).grid(row=4, column=0, columnspan=2, pady=5)
tk.Button(root, text="Delete Product", command=delete_product).grid(row=4, column=2, columnspan=2, pady=5)


display = tk.Text(root, width=50, height=15)
display.grid(row=5, column=0, columnspan=4, padx=10, pady=10)
tk.Button(root, text="View All Products", command=view_products).grid(row=6, column=0, columnspan=4, pady=5)


view_products()
root.mainloop()


conn.close()
