weather = input("Enter weather (sunny/rainy/cloudy): ").lower()
if weather == "sunny":
    print("Decision: Do NOT play outside.")
elif weather == "cloudy":
    print("Decision: Yes, you can play outside.")
elif weather == "rainy":
    wind = input("Is it windy? (yes/no): ").lower()
    if wind == "yes":
        print("Decision: Do NOT play outside.")
    else:
        print("Decision: Yes, you can play outside.")
else:
    print("Invalid input!")
