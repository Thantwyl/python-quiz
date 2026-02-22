library = ["python", "java", "c++", "javascript", "ruby", "programming", 'professional python']
cmd_list = {"1": "list", "2": "search", "3": "register", "4": "delete", "5": "exit"}

def list_cmd():
    print("\nListing all books in the library...")
    if len(library) == 0:
        print("No books found in the library.")
    else:
        for idx, book in enumerate(library, start=1):
            print(f"{idx}. {book}")  

def search_cmd():
    print("\nSearching for book in the library...")
    query = input("Enter the book name to search : ").strip().lower()
    matches = []
    for idx, book in enumerate(library, start=1):
        if query in book.lower():
            matches.append((idx, book))
    if matches:
        for idx, book in matches:
            print(f"{idx}. {book}")
    else:
        print(f"'{query}' is not found in the library.")

def register_cmd():
    print("\nRegistering a new book in the library...")
    new_book = input("Enter the name of the book to register : ").strip()
    if new_book in library:
        print(f"'{new_book}' is already registered in the library.")
    elif new_book == "":
        print("Book name cannot be empty. Please try again.")
    else:
        library.append(new_book)
        print(f"'{new_book}' has been registered in the library.")

def delete_cmd():
    print("\nDeleting a book from the library...")
    del_book = input("Enter the name of the book to delete : ").strip()
    sure = input(f"Are you sure you want to delete '{del_book}'? (yes/no) : ").strip().lower()
    if sure != "yes":
        print("Deletion cancelled.")
        return
    if del_book in library:
        library.pop(library.index(del_book))
        print(f"'{del_book}' has been deleted from the library.")
    else:
        print(f"'{del_book}' is not found in the library. Cannot delete.")

print("Welcome to the Library Management System!\n")
print("Please select an option:")
print("1. list")
print("2. search")
print("3. register")
print("4. delete")
print("5. exit")

is_end = True
while is_end:
    cmd = input("\nEnter your option (1 - 5): ").strip().lower()
    if cmd not in cmd_list.keys() and cmd not in cmd_list.values():
        print("Invalid option. Please try again.")
        continue

    if cmd == "1" or cmd == "list":
        list_cmd()
    elif cmd == "2" or cmd == "search":
        search_cmd()
    elif cmd == "3" or cmd == "register":
        register_cmd()
    elif cmd == "4" or cmd == "delete":
        delete_cmd()
    elif cmd == "5" or cmd == "exit":
        print("\nExiting the program. Goodbye!")
        is_end = False