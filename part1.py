first_name = input("First name: ").strip().title()
last_name = input("Last name: ").strip().title()
city = input("City: ").strip().title()

age = int(input("Age: ").strip())

if age < 4:
    print("Too young")
    exit()

elif age > 17:
    print("Too old")
    exit()

can_swim = input("Can you swim? (yes/no): ").strip().lower()
allergies = input("Do you have any allergies? (yes/no): ").strip().lower()

swimmer = "Yes" if can_swim == "yes" else "No"

match age:
    case age if 4 <= age <= 8:
        age_group = "Small"

    case age if 9 <= age <= 12:
        age_group = "Medium"

    case age if 13 <= age <= 17:
        age_group = "Big"

print("\n REGISTRATION CARD")
print(f"Name: {first_name} {last_name}")
print(f"City: {city}")
print(f"Age: {age}")
print(f"Age Group: {age_group}")
print(f"Swimmer: {swimmer}")
print(f"Allergies: {allergies.title()}")