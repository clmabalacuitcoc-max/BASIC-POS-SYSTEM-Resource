# ===============================
# BASIC POS SYSTEM Resource
# ===============================

# Kani ls to store data sa mga brand na phones
brands = ["iPhone 11", "iPhone 12", "iPhone 13", "iPhone 14", "iPhone 15", "iPhone 16", "iPhone 17",
          "Xiaomi", "Redmi", "Samsung"]

prices = [35000, 40000, 45000, 50000, 55000, 60000, 65000, 15000, 12000, 25000]
stocks = [20] * len(brands)

# This line here kay to Track orders and sales
orders = []
sales = 0

# Default Owner login credentials gikan ni
owner_username = "archie"
owner_password = "321"

# This line here Is the Login Function gikan ni
def login():
    print("\n==== STEEZY GADGETS HUB LOGIN ====")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == owner_username and password == owner_password:
        print("Login successful! Welcome, Owner.")
        return True
    else:
        print("Invalid login. Try again.")
        return False


# para maka display Menu
def show_menu():
    print("\n======= AVAILABLE PHONES =======")
    print("No.\tBrand\t\tPrice\tStock")
    print("--------------------------------")
    for i in range(len(brands)):
        print(f"{i+1}\t{brands[i]:<12}\t{prices[i]}\t{stocks[i]} in stock")
    print("===============================")


# maka add Order. study ang Global ug para aha ang global sales
def add_order():
    global sales
    while True:
        show_menu()
        choice = input("Select item number (or '0' to finish): ")

        if choice == "0":
            break

        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(brands):
            print("Invalid choice. Try again.")
            continue

        index = int(choice) - 1
        if stocks[index] == 0:
            print("Sorry, this item is out of stock.")
            continue

        qty = int(input("Enter quantity: "))
        if qty > stocks[index]:
            print("Not enough stock available.")
            continue

        total_price = prices[index] * qty
        stocks[index] -= qty
        sales += total_price
        orders.append((brands[index], qty, total_price))
        print(f"Added {qty} {brands[index]}(s) - Total ₱{total_price}")


# this here is to View orders
def view_orders():
    if not orders:
        print("\nNo orders yet.")
    else:
        print("\n======= ORDER LIST =======")
        for i, (item, qty, total) in enumerate(orders):
            print(f"{i+1}. {item} x{qty} = ₱{total}")
        print("---------------------------")


# dari dayun maka View Total Sales
def view_total_sales():
    print(f"\nTotal Sales: ₱{sales}")


# line here is the Main Menu
def main():
    if not login():
        return

    while True:
        print("\n==== STEEZY GADGETS HUB POS ====")
        print("1. Add Order")
        print("2. View Orders")
        print("3. View Total Sales")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            view_total_sales()
        elif choice == "4":
            print("Exiting system. Thank you!")
            break
        else:
            print("Invalid choice. Try again.")


main()
