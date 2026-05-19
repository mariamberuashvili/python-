activities: tuple = ("swimming", "archery", "hiking", "painting", "football")

def show_menu(activities: tuple) -> None:
    print("\nMENU")

    for index, activity in enumerate(activities, start=1):
        print(f"{index}. {activity.title()}")

def select_activity(activities: tuple, chosen: list) -> list:

    choice = input("Choose an activity (number): ").strip()

    if not choice.isdigit():
        print("Error")
        return chosen

    index = int(choice) - 1

    if index < 0 or index >= len(activities):
        print("Invalid")
        return chosen

    activity = activities[index]

    if activity in chosen:
        print("Already selected")
        return chosen

    chosen.append(activity)
    print(f"{activity.title()} added!")

    return chosen


def build_camper(name: str, age: int, chosen: list) -> dict:

    if 4 <= age <= 8:
        group = "Small"
    elif 9 <= age <= 12:
        group = "Medium"
    else:
        group = "Big"

    return {
        "name": name,
        "age": age,
        "activities": chosen,
        "group": group
    }


def get_age() -> int:
    while True:
        age_input = input("Camper age: ").strip()

        if age_input.isdigit():
            return int(age_input)

        print("Please enter a valid number")


name = input("Camper name: ").strip().title()
age = get_age()

chosen_activities = []

done = False   

while not done:

    show_menu(activities)

    select_activity(activities, chosen_activities)

    exit_choice = input("\nDo you want to continue? (yes/no): ").strip().lower()

    if exit_choice == "no":
        done = True


camper_data = build_camper(name, age, chosen_activities)

print("\nCAMPER PROFILE")

for key, value in camper_data.items():
    print(f"{key.title()}: {value}")