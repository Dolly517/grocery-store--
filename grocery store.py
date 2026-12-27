import customtkinter as ctk
from tkinter import messagebox
import os, json

# ========================= Setup =========================
ctk.set_appearance_mode("light")   # "light" or "dark"
ctk.set_default_color_theme("blue") 

cart = {}
draft_file = "cart_draft.json"

# Sample Inventory (without images)
inventory = {
    "Fruits": [
        {"name":"Apple","price":50,"quantity":50},
        {"name":"Banana","price":20,"quantity":60},
        {"name":"Orange","price":30,"quantity":40},
        {"name":"Mango","price":60,"quantity":30},
        {"name":"Grapes","price":40,"quantity":45},
        {"name":"Papaya","price":35,"quantity":25},
        {"name":"Watermelon","price":80,"quantity":20},
        {"name":"Pineapple","price":70,"quantity":15},
        {"name":"Strawberry","price":90,"quantity":10},
        {"name":"Blueberry","price":120,"quantity":10},
        {"name":"Kiwi","price":60,"quantity":20},
        {"name":"Peach","price":50,"quantity":25},
        {"name":"Cherry","price":150,"quantity":8},
        {"name":"Lemon","price":25,"quantity":30},
        {"name":"Pomegranate","price":100,"quantity":10},
    ],
   "Dairy": [
        {"name":"Milk","price":30,"quantity":50},
        {"name":"Cheese","price":120,"quantity":20},
        {"name":"Yogurt","price":40,"quantity":30},
        {"name":"Butter","price":80,"quantity":15},
        {"name":"Paneer","price":150,"quantity":20},
        {"name":"Cream","price":60,"quantity":25},
        {"name":"Ice Cream","price":200,"quantity":10},
        {"name":"Milk Powder","price":250,"quantity":15},
        {"name":"Curd","price":35,"quantity":20},
        {"name":"Cheese Slices","price":90,"quantity":30},
        {"name":"Condensed Milk","price":70,"quantity":10},
        {"name":"Flavored Milk","price":50,"quantity":20},
        {"name":"Skimmed Milk","price":60,"quantity":25},
        {"name":"Lassi","price":40,"quantity":15},
        {"name":"Kefir","price":90,"quantity":10},
    ],
     "Bakery": [
        {"name":"Bread","price":20,"quantity":40},
        {"name":"Cake","price":200,"quantity":10},
        {"name":"Cookies","price":50,"quantity":30},
        {"name":"Biscuit","price":30,"quantity":50},
        {"name":"Brownie","price":80,"quantity":15},
        {"name":"Muffin","price":60,"quantity":20},
        {"name":"Croissant","price":90,"quantity":25},
        {"name":"Donut","price":40,"quantity":30},
        {"name":"Pie","price":120,"quantity":10},
        {"name":"Bagel","price":50,"quantity":20},
        {"name":"Roll","price":35,"quantity":25},
        {"name":"Puff","price":60,"quantity":15},
        {"name":"Bun","price":20,"quantity":30},
        {"name":"Tart","price":90,"quantity":10},
        {"name":"Scone","price":80,"quantity":15},
    ],
     "Beverages": [
        {"name":"Juice","price":60,"quantity":30},
        {"name":"Coffee","price":80,"quantity":25},
        {"name":"Tea","price":40,"quantity":40},
        {"name":"Soda","price":30,"quantity":50},
        {"name":"Energy Drink","price":120,"quantity":20},
        {"name":"Smoothie","price":150,"quantity":15},
        {"name":"Milkshake","price":100,"quantity":20},
        {"name":"Cold Coffee","price":90,"quantity":25},
        {"name":"Lemonade","price":50,"quantity":30},
        {"name":"Iced Tea","price":60,"quantity":25},
        {"name":"Coconut Water","price":40,"quantity":30},
        {"name":"Herbal Tea","price":70,"quantity":20},
        {"name":"Hot Chocolate","price":80,"quantity":15},
        {"name":"Protein Shake","price":150,"quantity":10},
        {"name":"Soya Milk","price":60,"quantity":20},
    ],
     "Snacks": [
        {"name":"Chips","price":30,"quantity":50},
        {"name":"Chocolate","price":50,"quantity":40},
        {"name":"Namkeen","price":60,"quantity":30},
        {"name":"Popcorn","price":40,"quantity":25},
        {"name":"Candy","price":20,"quantity":60},
        {"name":"Nuts","price":120,"quantity":15},
        {"name":"Dry Fruit Mix","price":150,"quantity":10},
        {"name":"Biscuits","price":30,"quantity":40},
        {"name":"Wafers","price":20,"quantity":50},
        {"name":"Snack Bars","price":50,"quantity":20},
        {"name":"Pretzels","price":60,"quantity":15},
        {"name":"Trail Mix","price":100,"quantity":10},
        {"name":"Granola Bars","price":80,"quantity":15},
        {"name":"Peanut Butter","price":150,"quantity":10},
        {"name":"Toffee","price":25,"quantity":30},
    ]
}

# ========================= Functions =========================
def add_to_cart(item):
    if item["quantity"] <= 0:
        messagebox.showinfo("Out of Stock", f"{item['name']} is out of stock!")
        return
    if item["name"] in cart:
        cart[item["name"]]["quantity"] += 1
    else:
        cart[item["name"]] = {"price": item["price"], "quantity": 1}
    item["quantity"] -= 1
    update_items()
    update_cart()

def update_items():
    for widget in products_frame.winfo_children():
        widget.destroy()

    items = inventory[selected_category.get()]
    for idx, item in enumerate(items):
        frame = ctk.CTkFrame(products_frame, width=200, height=160, corner_radius=15)
        frame.grid(row=idx//5, column=idx%5, padx=15, pady=15)
        
        # Product Info
        ctk.CTkLabel(frame, text=item["name"], font=("Arial", 15, "bold")).pack(pady=(8,0))
        ctk.CTkLabel(frame, text=f"₹{item['price']}", font=("Arial", 13)).pack()
        ctk.CTkLabel(frame, text=f"Stock: {item['quantity']}", font=("Arial", 11)).pack(pady=(0,5))

        # Add to Cart Button
        ctk.CTkButton(frame, text="Add to Cart 🛒", width=140, corner_radius=20,
                      command=lambda i=item: add_to_cart(i)).pack(pady=8)

def update_cart():
    for widget in cart_frame.winfo_children():
        widget.destroy()
    total = 0
    ctk.CTkLabel(cart_frame, text="🛒 Your Cart", font=("Arial",18,"bold")).pack(pady=10)
    cart_box = ctk.CTkScrollableFrame(cart_frame, width=250, height=400, corner_radius=10)
    cart_box.pack(pady=5, padx=10)

    for item, details in cart.items():
        text = f"{item} x {details['quantity']} = ₹{details['price']*details['quantity']}"
        ctk.CTkLabel(cart_box, text=text, font=("Arial",12)).pack(anchor="w", pady=2)
        total += details['price'] * details['quantity']

    ctk.CTkLabel(cart_frame, text=f"Total: ₹{total}", font=("Arial",15,"bold")).pack(pady=10)
    ctk.CTkButton(cart_frame, text="Generate Bill ✅", corner_radius=20, fg_color="green",
                  command=generate_bill).pack(pady=5)
    ctk.CTkButton(cart_frame, text="Save Draft 💾", corner_radius=20, fg_color="orange",
                  command=save_draft).pack(pady=5)
    ctk.CTkButton(cart_frame, text="Load Draft 📂", corner_radius=20, fg_color="blue",
                  command=load_draft).pack(pady=5)

def generate_bill():
    if not cart:
        messagebox.showinfo("Cart Empty", "Your cart is empty!")
        return
    bill_text = "🧾 Grocery AI Store Bill\n\n"
    total = 0
    for item, details in cart.items():
        line = f"{item} x {details['quantity']} = ₹{details['price']*details['quantity']}\n"
        bill_text += line
        total += details['price']*details['quantity']
    bill_text += f"\n------------------------\nTOTAL: ₹{total}\n\n✅ Thank you for shopping!"

    # Show Bill in New Window
    bill_window = ctk.CTkToplevel(root)
    bill_window.title("Generated Bill")
    bill_window.geometry("400x500")
    ctk.CTkLabel(bill_window, text=bill_text, font=("Courier New",14), justify="left").pack(pady=20, padx=20)

    cart.clear()
    update_cart()
    update_items()

def save_draft():
    if not cart:
        messagebox.showinfo("Cart Empty", "No items to save in draft!")
        return
    with open(draft_file, "w") as f:
        json.dump(cart, f)
    messagebox.showinfo("Draft Saved", "Your cart has been saved!")

def load_draft():
    if os.path.exists(draft_file):
        with open(draft_file, "r") as f:
            loaded_cart = json.load(f)
        cart.clear()
        cart.update(loaded_cart)
        messagebox.showinfo("Draft Loaded", "Draft loaded successfully!")
        update_cart()
    else:
        messagebox.showinfo("No Draft", "No draft found!")

# ========================= Main Window =========================
root = ctk.CTk()
root.title("Grocery AI Store")
root.geometry("1350x800")

# Header
header = ctk.CTkFrame(root, height=80, corner_radius=0, fg_color="#1E90FF")
header.pack(fill="x")
ctk.CTkLabel(header, text="🛒 Grocery AI Store", font=("Arial",28,"bold"), text_color="white").pack(pady=20)

# Category selection
category_frame = ctk.CTkFrame(root, height=50, fg_color="#f5f5f5")
category_frame.pack(fill="x", pady=5)
selected_category = ctk.StringVar(value="Fruits")
for cat in inventory.keys():
    ctk.CTkButton(category_frame, text=cat, width=120, corner_radius=20,
                  command=lambda c=cat: [selected_category.set(c), update_items()]).pack(side="left", padx=10, pady=10)

# Main Frames
main_frame = ctk.CTkFrame(root)
main_frame.pack(fill="both", expand=True)

products_frame = ctk.CTkScrollableFrame(main_frame, width=900, height=600)
products_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

cart_frame = ctk.CTkFrame(main_frame, width=300, fg_color="#f8f8f8")
cart_frame.pack(side="right", fill="y", padx=10, pady=10)

# Initialize
update_items()
update_cart()

root.mainloop()
