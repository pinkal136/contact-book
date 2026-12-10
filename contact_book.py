
import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

            if isinstance(contacts, list):
                return [
                    contact for contact in contacts
                    if isinstance(contact, dict)
                    and all(
                        key in contact
                        for key in ["name", "phone", "email"]
                    )
                ]

            return []

    except (json.JSONDecodeError, OSError):
        return []


# Save contacts to JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add a new contact
def add_contact(contacts):
    print("\n--- Add Contact ---")

    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")


# List all contacts
def list_contacts(contacts):
    print("\n--- Contact List ---")

    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


# Search contacts by part of a name
def search_contact(contacts):
    print("\n--- Search Contact ---")

    search_name = input("Enter name to search: ").strip().lower()

    if not search_name:
        print("Please enter a search name.")
        return

    found = False

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("\nContact Found:")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("No matching contacts found.")


# Edit an existing contact
def edit_contact(contacts):
    print("\n--- Edit Contact ---")

    search_name = input("Enter the name to edit: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search_name and search_name in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    for index, contact in enumerate(matches, start=1):
        print(f"{index}. {contact['name']} - {contact['phone']}")

    try:
        choice = int(input("Choose contact number: "))

        if choice < 1 or choice > len(matches):
            print("Invalid selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    contact = matches[choice - 1]

    print("Leave a field blank to keep its current value.")

    name = input(f"New name ({contact['name']}): ").strip()
    phone = input(f"New phone ({contact['phone']}): ").strip()
    email = input(f"New email ({contact['email']}): ").strip()

    if name:
        contact["name"] = name

    if phone:
        contact["phone"] = phone

    if email:
        contact["email"] = email

    save_contacts(contacts)

    print("Contact updated successfully!")


# Delete a contact
def delete_contact(contacts):
    print("\n--- Delete Contact ---")

    search_name = input("Enter the name to delete: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search_name and search_name in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    for index, contact in enumerate(matches, start=1):
        print(f"{index}. {contact['name']} - {contact['phone']}")

    try:
        choice = int(input("Choose contact number to delete: "))

        if choice < 1 or choice > len(matches):
            print("Invalid selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    contact = matches[choice - 1]

    confirm = input(
        f"Are you sure you want to delete {contact['name']}? (y/n): "
    ).lower()

    if confirm == "y":
        contacts.remove(contact)
        save_contacts(contacts)
        print("Contact deleted successfully!")
    else:
        print("Deletion cancelled.")


# Main program
def main():
    contacts = load_contacts()

    while True:
        print("\n============================")
        print("       CONTACT BOOK")
        print("============================")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            list_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            edit_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
