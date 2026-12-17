
class DigitalLocker:

    def __init__(self, locker_name):
        self.locker_name = locker_name
        self.items = []

    def add_item(self, item):
        self.items.append(item)
        print("Item added successfully!")

    def view_items(self):
        print("\nStored Items:")
        for item in self.items:
            print("-", item)

    def search_item(self, item):
        if item in self.items:
            print("Item found!")
        else:
            print("Item not found!")


# Creating an object
locker = DigitalLocker("My Personal Locker")

while True:
    print("\n===== SMART DIGITAL LOCKER =====")
    print("1. Add Item")
    print("2. View Items")
    print("3. Search Item")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item name: ")
        locker.add_item(item)

    elif choice == "2":
        locker.view_items()

    elif choice == "3":
        item = input("Enter item to search: ")
        locker.search_item(item)

    elif choice == "4":
        print("Thank you for using Smart Digital Locker!")
        break

    else:
        print("Invalid choice!")
