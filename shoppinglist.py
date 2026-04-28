shopping_list = []

while True:
    print("\n--- Shopping List Menu ---")
    print("1. Add item")
    print("2. View list")
    print("3. Remove item")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        item = input("Enter item to add: ")
        shopping_list.append(item)
        print(f"{item} added to the list.")

    elif choice == "2":
        if not shopping_list:
            print("Your shopping list is empty.")
        else:
            print("\nYour Shopping List:")
            for i, item in enumerate(shopping_list, start=1):
                print(f"{i}. {item}")

    elif choice == "3":
        if not shopping_list:
            print("Your shopping list is empty.")
        else:
            for i, item in enumerate(shopping_list, start=1):
                print(f"{i}. {item}")
            try:
                remove_index = int(input("Enter 1item number to remove: "))
                removed_item = shopping_list.pop(remove_index - 1)
                print(f"{removed_item} removed from the list.")
            except:
                print("Invalid input.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")

git config --global user.name "rayos"
git config --global user.email "rayos.rayosleojr@gmail.com"
