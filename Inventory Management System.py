inventory = {}

def add_product():
    name = input("Product name: ")
    qty = int(input("Quantity: "))
    inventory[name] = qty

def update_product():
    name = input("Product name: ")
    if name in inventory:
        inventory[name] += int(input("Add quantity: "))

def view_inventory():
    for p, q in inventory.items():
        print(p, ":", q)

while True:
    print("\n1.Add  2.Update  3.View  4.Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        update_product()
    elif choice == "3":
        view_inventory()
    elif choice == "4":
        break
