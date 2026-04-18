
#Product Catalog

product_catalog = {
    "apples": {
        "price": 150.00,
        "stock": 20,
    },
    "rice": {
        "price": 450.00,
        "stock": 15,
    },
    "eggs": {
        "price": 350.00,
        "stock": 10,
    },
    "milk": {
        "price": 300.00,
        "stock": 7,
    },
    "olive oil": {
        "price": 1200.00,
        "stock": 6,
    },
    "sparkling water": {
        "price": 200.00,
        "stock": 20,
    },
    "cutting board": {
        "price": 600.00,
        "stock": 8,
    },
    "detergent": {
        "price": 1100.00,
        "stock": 12,
    },
    "paper towels": {
        "price": 250.00,
        "stock": 25,
    },
    "coffee maker": {
        "price": 7000.00,
        "stock": 13,
    }
}


# Display products

def display_products():
    print("\n---Available Products---")
    for name, info in product_catalog.items():
        print(f"{name} - ${info['price']:.2f} ({info['stock']} in stock)")


# Add to cart

def add_to_cart(cart, product_name, quantity):

    if product_name not in product_catalog:
        print("Product not found.")
        return

    product = product_catalog[product_name]

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    if quantity > product['stock']:
        print(f"Sorry, only {product['stock']} left in stock.")
        return

# Check if already in cart
    for item in cart:
        if item['name'] == product_name:
            item['quantity'] += quantity
            product['stock'] -= quantity
            print(f"Updated {product_name} quantity in cart.")
            return

# New item
    cart.append({
        "name": product_name,
        "quantity": quantity,
        "price": product['price']
    })
    product['stock'] -= quantity
    print(f"Added {quantity} {product_name}(s) to your cart.")


# View cart

def view_cart(cart):
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\n--- Your Cart ---")
    total = 0

    for item in cart:
        item_total = item['quantity'] * item['price']
        total += item_total
        print(f"{item['name'].title():<20} x{item['quantity']} @ ${item['price']:.2f}")

    print("-" * 40)
    print(f"Total: ${total:.2f}")


# Remove an item from cart

def remove_from_cart(cart):
    if not cart:
        print("\nYour cart is empty.")
        return

    view_cart(cart)

    product_name = input("\nEnter the name of the item to remove: ").lower()

    found = False

    for item in cart:
        if item['name'] == product_name:
            cart.remove(item)
            product_catalog[product_name]['stock'] += item['quantity']
            print(f"{product_name.title()} removed from cart.")
            found = True
            return

    if not found:
        print("Item not found in cart.")


# Checkout

def checkout(cart):
    if not cart:
        print("\nYour cart is empty")
        return

    subtotal = sum(item['quantity'] * item['price'] for item in cart)

    discount = 0
    if subtotal > 5000:
        discount = subtotal * 0.05

    taxable_amount = subtotal - discount
    tax = taxable_amount * 0.10
    total = taxable_amount + tax

    print("\n--- Order Summary ---")
    print(f"Subtotal:       ${subtotal:.2f}")
    print(f"Discount (5%):  -${discount:.2f}")
    print(f"Tax (10%):      ${tax:.2f}")
    print(f"Total Due:      ${total:.2f}")

# Payment loop
    while True:
        try:
            payment = float(input("\nEnter payment: $"))

            if payment < total:
                print(f"Insufficient. You still owe ${total - payment:.2f}")

            else:
                change = payment - total
                print(f"Change: ${change:.2f}")

                generate_receipt(cart, subtotal, discount, tax, total, float(payment), change)

                cart.clear()
                print("\nTransaction complete.")
                break

        except ValueError:
            print("Invalid input. Enter a number.")


# Receipt Generator

def generate_receipt(cart, subtotal, discount, tax, total, payment, change):
    print("\n" + "=" * 40)
    print("       BEST BUY RETAIL STORE")
    print("            RECEIPT")
    print("=" * 40)

    for item in cart:
        item_total = item['quantity'] * item['price']   
        print(f"{item['name'].title():<15} x{item['quantity']} = ${item_total:.2f}")

    print("-" * 40)
    print(f"Subtotal:     ${subtotal:.2f}")             
    print(f"Discount:    -${discount:.2f}")
    print(f"Tax:          ${tax:.2f}")
    print(f"Total Due:    ${total:.2f}")
    print(f"Amount Paid:  ${payment:.2f}")
    print(f"Change:       ${change:.2f}")
    print("=" * 40)
    print("   THANK YOU FOR SHOPPING!")
    print("=" * 40)


# Low stock alerts

def check_low_stock():
    print("\n--- Low Stock Alerts ---")
    found = False

    for name, info in product_catalog.items():
        if info['stock'] < 5:
            print(f"WARNING: {name.title()} - Only {info['stock']} left.")
            found = True

    if not found:
        print("All products are well stocked.")


# Main Menu loop

def main():
    cart = []

    while True:                             
        print("\n-----BEST BUY POS-----")
        print("1. View Products")
        print("2. Add Item to Cart")
        print("3. View Cart")
        print("4. Remove Item from Cart")
        print("5. Checkout")
        print("6. Check Low Stock")
        print("7. Exit")

        choice = input("Select option: ")

        if choice == "1":                   
            display_products()

        elif choice == "2":
            product_name = input("Product name: ").lower()
            qty = input("Quantity: ")

            if qty.isdigit() and int(qty) > 0:
                add_to_cart(cart, product_name, int(qty))
            else:
                print("Enter a valid quantity.")

        elif choice == "3":
            view_cart(cart)

        elif choice == "4":
            remove_from_cart(cart)

        elif choice == "5":
            checkout(cart)

        elif choice == "6":
            check_low_stock()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


main()
