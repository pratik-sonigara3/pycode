products = {
    1: {"name": "Laptop", "stock": 10},
    2: {"name": "Mouse", "stock": 25},
    3: {"name": "Keyboard", "stock": 5},
    4: {"name": "Monitor", "stock": 8},
    5: {"name": "Printer", "stock": 12}
}

print("========== PRODUCT LIST ==========")

print("1. Laptop - Stock: 10") 
print("2. Mouse - Stock: 25")
print("3. Keyboard - Stock: 5")
print("4. Monitor - Stock: 8")
print("5. Printer - Stock: 12")

choose=int(input("Enter choice: "))

if choose in products:
    quantity=int(input("Enter order quantity: "))
    if quantity>0:
        name=products[choose]["name"]
        stock=products[choose]["stock"]
        print("\n========== ORDER DETAILS ==========")
        print("Product Name:",name)
        print("Available Stock:",stock)
        print("Order Quantity:",quantity)

        if quantity <= stock:
            remaining=stock - quantity
            products[choose]["stock"] = remaining
            print("Remaining Stock:", remaining)
            print("Sales Order Confirmed Successfully!")
        else:
            shortage=quantity - stock
            print("Shortage Quantity:", shortage)
            print("Insufficient Stock!")
            print("Order Cannot Be Confirmed.")
    else:
        print("Invalid Quantity!")
else:
    print("Invalid Product Choice!")
