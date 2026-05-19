import copy

def build_camper(name: str, age: int, city: str, activities: list) -> dict:

    if 4 <= age <= 8:
        group = "Small"
    elif 9 <= age <= 12:
        group = "Medium"
    else:
        group = "Big"

    return {"name": name, "age": age, "city": city, "activities": activities, "group": group }


def register_campers(n: int) -> list[dict]:

    campers = []

    for i in range(n):
        print(f"\n--- Camper {i + 1} ---")

        name = input("Name: ").strip().title()
        age = int(input("Age: ").strip())
        city = input("City: ").strip().title()

        activities = input("Activities: ").lower().split(",")

        camper = build_camper(name, age, city, activities)
        campers.append(camper)

    return campers


def update_camper(*campers, **updates):

    for camper in campers:
        for key, value in updates.items():
            camper[key] = value


def get_all_activities(campers: list) -> set:

    all_activities = set()

    for camper in campers:
        for activity in camper["activities"]:
            all_activities.add(activity.strip())

    return all_activities


def group_summary(campers: list) -> None:

    print("\n--- CAMPER SUMMARY ---")

    for index, camper in enumerate(campers, start=1):
        print(f"\nCamper #{index}")

        for key, value in camper.items():
            print(f"{key.title()}: {value}")



def clone_camper(camper: dict) -> dict:
    return copy.deepcopy(camper)



def main():

    campers = []

    while True:

        print("\n=== CAMP MENU ===")
        print("1. Register campers")
        print("2. Show summary")
        print("3. Update all campers city")
        print("4. Show all activities")
        print("5. Clone first camper")
        print("0. Exit")

        option = input("Choose option: ").strip()

 
        if option == "1":
            n = int(input("How many campers? ").strip())
            campers = register_campers(n)

    
        elif option == "2":
            if campers:
                group_summary(campers)
            else:
                print("No campers registered")

   
        elif option == "3":
            city = input("New city: ").strip().title()
            update_camper(*campers, city=city)
            print("Updated successfully")

       
        elif option == "4":
            print(get_all_activities(campers))

       
        elif option == "5":
            if campers:
                clone = clone_camper(campers[0])
                clone["name"] = "CLONED CAMPER"
                campers.append(clone)
                print("Camper cloned")
            else:
                print("No campers to clone")

       
        elif option == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option")



main()