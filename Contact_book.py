def add_contact(name, phone):
    with open("contacts.txt", "a") as f:
        f.write(f"{name},{phone}\n")

def view_contacts():
    try:
        with open("contacts.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No contacts found")

def search_contact(name):
    try:
        with open("contacts.txt", "r") as f:
            for line in f:
                if line.startswith(name + ","):
                    print("Found:", line)
                    return
        print("Contact not found")
    except FileNotFoundError:
        print("No contacts file found")

while True:
    print("1.Add 2.View 3.Search 4.Exit")
    ch = input("Choice: ")
    if ch == "1":
        add_contact(input("Name: "), input("Phone: "))
    elif ch == "2":
        view_contacts()
    elif ch == "3":
        search_contact(input("Search Name: "))
    elif ch == "4":
        break