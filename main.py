from services import auth, inventory, billing
from models.cart import Cart
from database.db import init_db
import datetime

def admin_panel():
    while True:
        try:
            print("\nAdmin Panel")
            print("1. Add Item\n2. Update Item\n3. Delete Item\n4. View Items\n5. Logout")
            choice = input("Choose: ")

            if choice == "1":
                name = input("Item name: ")
                price = int(input("Price: "))
                stock = int(input("Stock: "))
                inventory.add_item(name, price, stock)
            elif choice == "2":
                item_id = int(input("Item ID: "))
                price = int(input("New price: "))
                stock = int(input("New stock: "))
                inventory.update_item(item_id, price, stock)
            elif choice == "3":
                item_id = int(input("Item ID to delete: "))
                inventory.delete_item(item_id)
            elif choice == "4":
                for item in inventory.get_items():
                    print(f"{item[0]}. {item[1]} | ₹{item[2]} | Stock: {item[3]}")
            elif choice == "5":
                break
        except Exception as e:
            print(f"Admin panel error: {e}")

def user_panel():
    cart = Cart()
    try:
        while True:
            print("\nUser Panel")
            print("1. View Items\n2. Add to Cart\n3. Remove from Cart\n4. View Cart\n5. Checkout\n6. Logout")
            choice = input("Choose: ")

            if choice == "1":
                for item in inventory.get_items():
                    print(f"{item[0]}. {item[1]} | ₹{item[2]} | Stock: {item[3]}")
            elif choice == "2":
                try:
                    item_id = int(input("Item ID: "))
                    qty = int(input("Quantity: "))
                    items = inventory.get_items()
                    valid_ids = [item[0] for item in items]

                    if item_id not in valid_ids:
                        print("Item not found in inventory.")
                    else:
                            item = next((i for i in items if i[0] == item_id), None)
                            available_stock = item[3]  # item[3] is stock

                            if qty > available_stock:
                                print(f"Only {available_stock} units available. Please enter a lower quantity.")
                            else:
                                cart.add_item(item_id, qty)
                                print("Item Add Sucessfully now your cart:")
                                for item_id, qty in cart.view_cart().items():
                                    print(f"Item ID {item_id} quantity {qty}")
                except ValueError:
                    print("Please enter valid numbers.")
                except Exception as e:
                    print(f"Error adding to cart: {e}")

            # elif choice == "2":
            #     item_id = int(input("Item ID: "))
            #     qty = int(input("Quantity: "))
            #     cart.add_item(item_id, qty)

            elif choice == "3":
                item_id = int(input("Item ID to remove: "))
                cart.remove_item(item_id)
            elif choice == "4":
                print("Your Cart:")
                print("Items Present in your cart at now:")
                for item_id, qty in cart.view_cart().items():
                    print(f"Item ID {item_id} quantity {qty}")
            elif choice == "5":
                items = inventory.get_items()
                total = billing.calculate_total(cart, items)

                #  Update stock
                for item_id, qty in cart.view_cart().items():
                    for item in items:
                        if item[0] == item_id:
                            new_stock = item[3] - qty
                            inventory.update_item(item_id, item[2], new_stock)

                # Generate receipt
                
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                receipt_filename = f"receipt_{timestamp}.txt"

                with open(receipt_filename, "w",encoding="utf-8") as receipt:
                    receipt.write("Grocery Store Receipt\n")
                    receipt.write(f"Date: {datetime.datetime.now()}\n")
                    receipt.write("-" * 30 + "\n")
                    for item_id, qty in cart.view_cart().items():
                        for item in items:
                            if item[0] == item_id:
                                name = item[1]
                                price = item[2]
                                subtotal = price * qty
                                receipt.write(f"{name} (x{qty}) - ₹{subtotal}\n")
                    receipt.write("-" * 30 + "\n")
                    receipt.write(f"Total: ₹{total}\n")
                    receipt.write("Thank you for shopping with us!\n")

                print(f"Total Amount: ₹{total}")
                print("Receipt saved as", receipt_filename)

                cart = Cart()  # Clear cart

                again = input("Do you want to continue shopping? (yes/no): ").lower()
                if again != "yes":
                    break
            
            # elif choice == "5":
            #     items = inventory.get_items()
            #     total = billing.calculate_total(cart, items)

            #     #  Update stock after checkout
            #     for item_id, qty in cart.view_cart().items():
            #         for item in items:
            #             if item[0] == item_id:
            #                 new_stock = item[3] - qty
            #                 inventory.update_item(item_id, item[2], new_stock)  # item[2] is price
                

            #     print(f"Total Amount: ₹{total}")
            #     print(" Thank you for shopping!")

            #     #  Clear cart after checkout
            #     cart = Cart()

            #     #  Ask user if they want to continue
            #     again = input("Do you want to continue shopping? (yes/no): ").lower()
            #     if again != "yes":
            #         break  # Exit user panel only if user says no
                    
            elif choice == "6":
                break
    except Exception as e:
        print(f"User panel error: {e}")    

def main():
    init_db()
    while True:
        print("\nWelcome to Grocery Manager")
        print("1. Register as User")
        print("2. Login as User")
        print("3. Login as Admin")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            auth.register()
        elif choice == "2":
            username, role = auth.login()
            if role == "user":
                user_panel()
        elif choice == "3":
            username, role = auth.login()
            if role == "admin":
                admin_panel()
            else:
                print("Access denied. Not an admin.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()