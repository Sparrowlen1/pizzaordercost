print("Welcome to the Python Pizza Order Cost Calculator")

pizza_size = input("Enter pizza size (small or large): ").lower()
toppings = int(input("Enter number of toppings: "))
delivery_distance = float(input("Enter delivery distance in miles: "))

if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    print("Invalid pizza size entered. Please choose small or large.")
    base_cost = 0

toppings_cost = toppings * 1

if delivery_distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (delivery_distance - 5) * 1

total_cost = base_cost + toppings_cost + delivery_fee

print(f"\nOrder Summary:")
print(f"Pizza size: {pizza_size.capitalize()}")
print(f"Number of toppings: {toppings}")
print(f"Delivery distance: {delivery_distance} miles")
print(f"Base cost: ${base_cost}")
print(f"Toppings cost: ${toppings_cost}")
print(f"Delivery fee: ${delivery_fee}")
print(f"Total cost: ${total_cost}")