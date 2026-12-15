import json

# Read JSON File
def load_incidents():
    try:
        with open("incidents.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# Save JSON File
def save_incidents():
    with open("incidents.json", "w") as file:
        json.dump(incidents, file, indent=4)


# Add Incident
def add_incident():
    id = input("Enter Incident ID: ")

    for incident in incidents:
        if incident["id"] == id:
            print("Incident ID Already Exists")
            return

    application = input("Enter Application Name: ")
    priority = input("Enter Priority: ")
    status = input("Enter Status: ")

    incident = {
        "id": id,
        "application": application,
        "priority": priority,
        "status": status
    }

    incidents.append(incident)
    save_incidents()

    print("Incident Added Successfully")


# Update Incident Status
def update_status():
    id = input("Enter Incident ID: ")

    for incident in incidents:
        if incident["id"] == id:
            status = input("Enter New Status: ")
            incident["status"] = status

            save_incidents()

            print("Status Updated Successfully")
            return

    print("Incident Not Found")


# Search Incident
def search_incident():
    id = input("Enter Incident ID: ")

    for incident in incidents:
        if incident["id"] == id:
            print(incident)
            return

    print("Incident Not Found")


# Display Unresolved Incidents
def unresolved_incidents():
    print("\nUnresolved Incidents:")

    for incident in incidents:
        if incident["status"].lower() != "closed":
            print(incident)


# Main Program
incidents = load_incidents()

while True:
    print("\n----- Incident Management -----")
    print("1. Add Incident")
    print("2. Update Incident Status")
    print("3. Search Incident")
    print("4. Display Unresolved Incidents")
    print("5. Display All Incidents")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_incident()

    elif choice == "2":
        update_status()

    elif choice == "3":
        search_incident()

    elif choice == "4":
        unresolved_incidents()

    elif choice == "5":
        for incident in incidents:
            print(incident)

    elif choice == "6":
        print("Exiting Program")
        break

    else:
        print("Invalid Choice")