import json
import os
import re

FILE_NAME = "contacts.json"


# -----------------------------
# File Handling
# -----------------------------
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# -----------------------------
# Validation
# -----------------------------
def valid_phone(phone):
    return phone.isdigit() and len(phone) == 10


def valid_email(email):
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return re.match(pattern, email)


# -----------------------------
# Add Contact
# -----------------------------
def add_contact():
    contacts = load_contacts()

    print("\nAdd New Contact")
    print("-" * 30)

    name = input("Name : ").strip()

    while True:
        phone = input("Phone (10 digits): ").strip()

        if valid_phone(phone):
            break

        print("Invalid Phone Number!")

    while True:
        email = input("Email : ").strip()

        if valid_email(email):
            break

        print("Invalid Email!")

    address = input("Address : ").strip()

    contacts.append(
        {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }
    )

    save_contacts(contacts)

    print("\nContact Added Successfully!")


# -----------------------------
# View Contacts
# -----------------------------
def view_contacts():
    contacts = load_contacts()

    if len(contacts) == 0:
        print("\nNo Contacts Found.")
        return

    print("\nCONTACT LIST")
    print("=" * 70)

    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("-" * 30)
        print("Name    :", contact["name"])
        print("Phone   :", contact["phone"])
        print("Email   :", contact["email"])
        print("Address :", contact["address"])


# -----------------------------
# Search Contact
# -----------------------------
def search_contact():
    contacts = load_contacts()

    keyword = input("\nEnter Name or Phone : ").lower()

    found = False

    for contact in contacts:

        if keyword in contact["name"].lower() or keyword in contact["phone"]:

            print("\nContact Found")
            print("-" * 30)
            print("Name    :", contact["name"])
            print("Phone   :", contact["phone"])
            print("Email   :", contact["email"])
            print("Address :", contact["address"])

            found = True

    if not found:
        print("\nContact Not Found.")


# -----------------------------
# Update Contact
# -----------------------------
def update_contact():
    contacts = load_contacts()

    phone = input("\nEnter Phone Number : ")

    for contact in contacts:

        if contact["phone"] == phone:

            print("\nLeave Blank To Keep Previous Value")

            new_name = input(f"Name ({contact['name']}): ")
            new_email = input(f"Email ({contact['email']}): ")
            new_address = input(f"Address ({contact['address']}): ")

            if new_name:
                contact["name"] = new_name

            if new_email:

                if valid_email(new_email):
                    contact["email"] = new_email

            if new_address:
                contact["address"] = new_address

            save_contacts(contacts)

            print("\nContact Updated Successfully!")

            return

    print("\nContact Not Found.")