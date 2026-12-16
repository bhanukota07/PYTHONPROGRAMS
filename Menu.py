menu = {"pizza": 200.00,
        "naans": 40.00,
        "fries": 25.00,
        "soda": 10.00}
cart = []
total = 0

print("----------MENU----------")
for key , value in menu.items():
    print(f"{key:10}: rs{value:.2f}")

print("-----------------------")
while True:
    food  = input("Select an item (q to quit): ").lower()
    if food == "q" :
        break
    elif menu.get(food) is not None:
        cart.append(food)

print(cart)
print("-----YOURORDER------")

for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"Total is: rs{total:.2f}")    