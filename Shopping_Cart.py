import tkinter as tk
from tkinter import messagebox

def shopping_cart_app():
  cart = {}

  products = {
      "1": ("iPhone 16 Pro", 139999),
      "2": ("Samsung Galaxy Book 4", 99999),
      "3": ("MacBook M4 Pro", 179999),
      "4": ("Samsung Z Fold 7", 199999)
  }

  def add_product():
    pid = product_entry.get()
    if pid in products:
      if pid in cart:
        cart[pid]["qty"] += 1
      else:
        name, price = products[pid]
        cart[pid] = {"name": name, "price": price, "qty": 1}
      messagebox.showinfo("Success", f"{products[pid][0]} added to cart")
    else:
      messagebox.showerror("Error", "Invalid product ID")
  

  def view_cart():
    if not cart:
      messagebox.showinfo("Cart", "Cart is empty")
      return
    cart_items = "\n".join([f"{item['name']} - {item['qty']} x {item['price']}Rs" for item in cart.values()])
    messagebox.showinfo("Cart Items", cart_items)
  
  def calculate_bill():
    total = sum(item['price'] * item['qty'] for item in cart.values())
    messagebox.showinfo("Total Bill", f"Total: {total}Rs.")
  
  window = tk.Tk()
  window.title("Shopping Cart App")
  window.geometry("500x400")
  product_text = "\n".join([f"{pid} - {info[1]}Rs" for pid, info in products.items()])
  tk.Label(window, text = "Available Products:", font = ("Helvetica", 12, "bold")).pack()
  tk.Label(window, text = product_text, justify = "left", font = ("Helvetica", 10)).pack(pady = 5)
  tk.Label(window, text = "Enter product ID:").pack()
  product_entry = tk.Entry(window)
  product_entry.pack()

  tk.Button(window, text = "Add product", command = add_product).pack(pady = 5)
  tk.Button(window, text = "View Cart", command = view_cart).pack(pady = 5)
  tk.Button(window, text = "calculate_bill", command = calculate_bill).pack(pady = 5)

  window.mainloop()

shopping_cart_app()