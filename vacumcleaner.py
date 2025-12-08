environment = {
    "A": "dirty",
    "B": "dirty"
}
location = "A"
print("Initial Environment:", environment)
if environment["A"] == "dirty":
    print("Cleaning Room A...")
    environment["A"] = "clean"
else:
    print("Room A is already clean.")
location = "B"
if environment["B"] == "dirty":
    print("Cleaning Room B...")
    environment["B"] = "clean"
else:
    print("Room B is already clean.")

print("\nFinal Environment:", environment)
