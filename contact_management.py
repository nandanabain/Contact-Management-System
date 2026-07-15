def add_contact(contacts):
    contact_name=input("Enter contact name: ").lower()
    if contact_name in contacts:
            print(f"⚠️ Contact '{contact_name.title()}' already exists.")
            return
    contact_number=input("Enter contact number: ")
    email=input("Enter  email: ")
    address=input("Enter address: ")
    dob=input("Enter date of birth: ")
    occupation=input("Enter occupation: ")
    company=input("Enter company: ")
    notes=input("Enter any additional notes: ")
    contacts[contact_name] = {
            "number": contact_number,
            "email": email,
            "address": address,
            "dob": dob,
            "occupation": occupation,
            "company": company,
            "notes": notes}
    print(f"✅ Contact '{contact_name.title()}' added successfully!")
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
    else:
        for name, info in contacts.items():
            print(f"Name: {name.title()}")
            print(f"Number: {info['number']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}")
            print(f"Date of Birth: {info['dob']}")
            print(f"Occupation: {info['occupation']}")
            print(f"Company: {info['company']}")
            print(f"Notes: {info['notes']}")
            print("-" * 30)
def search_contact(contacts):
    name=input("Enter the name to search for: ").lower()
    if name in contacts:
        info = contacts[name]
        view_contacts({name: info})
    else:
        print(f"❌ Contact '{name}' not found.")
    
def delete_contact(contacts):
    contact_name = input("Enter the name of the contact to delete: ").lower()
    if contact_name in contacts:
        del contacts[contact_name]
        print(f"✅ Contact '{contact_name}' deleted successfully!")
    else:
        print(f"❌ Contact '{contact_name}' not found.")
contacts={}
while True:
    print("\n" + "=" * 50)
    print("     Contact Management System     ")
    print("=" * 50)
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        add_contact(contacts)
    elif choice == '2':
        view_contacts(contacts)
    elif choice == '3':
        search_contact(contacts)
    elif choice == '4':
        delete_contact(contacts)
    elif choice == '5':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")
print("Thank you for using the Contact Management System.")