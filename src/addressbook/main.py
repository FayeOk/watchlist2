from models import Contact, ContactNotFoundError, ContactExistsError
from manager import manage_contacts

def print_menu():
    print("\n—————————Address Book——————————")
    print("1. Add contact")
    print("2. Delete contact")
    print("3. Update contact")
    print("4. Find contact")
    print("5. View all")
    print("6. Search contacts by keyword")
    print("0. Exit")

def main():
    manager = manage_contacts()
    
    i=1
    while i :
        print_menu()
        choice = input("choose an option:").strip()

        try:
            if choice == "1":
                name = input("Name: ").strip()
                phone = input("Phone: ").strip()
                while not phone:
                    print("Phone number cannot be empty, please try again.")
                    phone = input("Phone: ").strip()

                email = input("Email (press Enter to leave blank): ").strip() or None
                notes = input("Notes (press Enter to leave blank): ").strip() or None

                added = manager.add(name, phone, email, notes)
                print("Contact added:\n",added)

            elif choice == "2":
                name = input("Name to delete: ").strip()
                deleted = manager.delete(name)
                print("Deleted:\n", deleted)

            elif choice == "3":
                name = input("Name to update: ").strip()
                phone = input("New phone (press Enter to keep current): ").strip()
                email = input("New email (press Enter to keep current): ").strip()
                notes = input("New notes (press Enter to keep current): ").strip()

                #只更新用户真实输入的值
                updates = {}  #临时字典
                if phone:
                    updates["phone"] = phone
                if email:
                    updates["email"] = email
                if notes:
                    updates["notes"] = notes

                updated = manager.update(name, **updates)  #传给**kwargs
                print("Updated:\n", updated)

            elif choice == "4":
                name = input("Name to find: ").strip()
                contact = manager.contacts.get(name)
                if contact is None:
                    raise ContactNotFoundError(f"Contact '{name}' not found.")
                print(contact)

            elif choice == "5":
                contacts = manager.list_all()
                if not contacts:
                    print("No contacts found.")
                for contact in contacts:
                    print(contact)

            elif choice == "6":
                keyword = input("Search keyword: ").strip()
                results = manager.search_by_keyword(keyword)
                if not results:
                    print("No matching contacts.")
                for contact in results:
                    print(contact)

            elif choice == "0":
                i=0
                print("Goodbye.")
                break

            else:
                print("Invalid option. Please try again.")

        except (ContactExistsError, ContactNotFoundError) as e:
            print(f"Operation failed: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()