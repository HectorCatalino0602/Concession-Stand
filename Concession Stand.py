#Concession Stand Program
menu = {"hot dog": 2.50,
        "nachos": 3.00,
        "popcorn": 2.00,
        "soda": 2.50}
cart = []
total = 0
print("--------- Menu ---------")
for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("------------------------")

while True:
    food = input("Select an item (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("-----------YOUR ORDER------------")
for food in cart:
    total += menu.get(food)
    print(food, end=" ")
print()
print(f"Total: {total:.2f}")