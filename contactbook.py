#-------TASK 5----CONTACT BOOK-------
import json
import os
import time


# =======================================================
#                CONTACT MANAGEMENT SYSTEM
# =======================================================

CONTACT_FILE = "contacts.json"


# -------------------------------------------------------
#         LOAD CONTACTS FROM JSON FILE
# -------------------------------------------------------
def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return []

    try:
        with open(CONTACT_FILE, "r") as f:
            return json.load(f)
    except:
        return []


# -------------------------------------------------------
#         SAVE CONTACTS TO JSON FILE
# -------------------------------------------------------
def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as f:
        json.dump(contacts, f, indent=4)


# -------------------------------------------------------
#         DISPLAY NICE TITLE
# -------------------------------------------------------
def show_title():
    print("\n" + "="*60)
    print(" " * 18 + "CONTACT MANAGEMENT SYSTEM")
    print("="*60 + "\n")


# -------------------------------------------------------
#         ADD A NEW CONTACT
# -------------------------------------------------------
def add_contact(contacts):
    print("\n--- Add New Contact ---")

    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    address = input("Enter Address: ").strip()

    if not name or not phone:
        print("\nName & Phone number are required fields!\n")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("\nContact added successfully!\n")


# -------------------------------------------------------
#         VIEW ALL CONTACTS
# -------------------------------------------------------
def view_contacts(contacts):
    print("\n--- Contact List ---")

    if not contacts:
        print("\nNo contacts available.\n")
        return

    for idx, c in enumerate(contacts, start=1):
        print(f"\nContact {idx}")
        print("-" * 30)
        print(f"Name    : {c['name']}")
        print(f"Phone   : {c['phone']}")
        print(f"Email   : {c['email']}")
        print(f"Address : {c['address']}")
        print("-" * 30)

    print("\nTotal Contacts:", len(contacts), "\n")


# -------------------------------------------------------
#         SEARCH CONTACT BY NAME OR PHONE
# -------------------------------------------------------
def search_contact(contacts):
    print("\n--- Search Contact ---")
    query = input("Enter name or phone to search: ").lower().strip()

    results = []

    for c in contacts:
        if query in c["name"].lower() or query in c["phone"]:
            results.append(c)

    if not results:
        print("\nNo matching contacts found.\n")
        return

    print("\nSearch Results:\n")
    for idx, c in enumerate(results, start=1):
        print(f"\nResult {idx}")
        print("-" * 30)
        print(f"Name    : {c['name']}")
        print(f"Phone   : {c['phone']}")
        print(f"Email   : {c['email']}")
        print(f"Address : {c['address']}")
        print("-" * 30)

    print("\nTotal Matches:", len(results), "\n")


# -------------------------------------------------------
#         UPDATE EXISTING CONTACT
# -------------------------------------------------------
def update_contact(contacts):
    print("\n--- Update Contact ---")
    view_contacts(contacts)

    if not contacts:
        return

    try:
        index = int(input("Enter contact number to update: ")) - 1
        if index < 0 or index >= len(contacts):
            print("\nInvalid contact number!\n")
            return
    except:
        print("\nInvalid input!\n")
        return

    contact = contacts[index]

    print("\nLeave field empty to keep old value.\n")

    new_name = input(f"Name ({contact['name']}): ").strip()
    new_phone = input(f"Phone ({contact['phone']}): ").strip()
    new_email = input(f"Email ({contact['email']}): ").strip()
    new_address = input(f"Address ({contact['address']}): ").strip()

    if new_name:
        contact['name'] = new_name
    if new_phone:
        contact['phone'] = new_phone
    if new_email:
        contact['email'] = new_email
    if new_address:
        contact['address'] = new_address

    save_contacts(contacts)
    print("\nContact updated successfully!\n")


# -------------------------------------------------------
#         DELETE CONTACT
# -------------------------------------------------------
def delete_contact(contacts):
    print("\n--- Delete Contact ---")
    view_contacts(contacts)

    if not contacts:
        return

    try:
        index = int(input("Enter contact number to delete: ")) - 1
        if index < 0 or index >= len(contacts):
            print("\nInvalid contact number!\n")
            return
    except:
        print("\nInvalid input!\n")
        return

    confirm = input("Are you sure you want to delete? (y/n): ").lower()

    if confirm == "y":
        contacts.pop(index)
        save_contacts(contacts)
        print("\nContact deleted successfully!\n")
    else:
        print("\nDelete cancelled.\n")


# -------------------------------------------------------
#         MAIN MENU LOOP
# -------------------------------------------------------
def main():
    contacts = load_contacts()

    while True:
        show_title()

        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("\nExiting program. Goodbye!\n")
            time.sleep(1)
            break
        else:
            print("\nInvalid choice! Please try again.\n")

        input("Press Enter to continue...")


# -------------------------------------------------------
#                    RUN PROGRAM
# -------------------------------------------------------
main()
