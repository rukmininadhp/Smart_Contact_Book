import mysql.connector

# ------------------ ABSTRACTION ------------------
class Database:
    def __init__(self):
        self._conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="contact_book"
        )
        self._cursor = self._conn.cursor()

    def execute(self, query, values=None):
        self._cursor.execute(query, values or ())
        self._conn.commit()

    def fetch(self, query, values=None):
        self._cursor.execute(query, values or ())
        return self._cursor.fetchall()


# ------------------ ENCAPSULATION ------------------
class User(Database):
    def __init__(self):
        super().__init__()
        self.__current_user_id = None   # private variable

    def register(self, username, password):
        try:
            query = "INSERT INTO users (username, password) VALUES (%s, %s)"
            self.execute(query, (username, password))
            print("Registration successful!")
        except:
            print("Username already exists!")

    def login(self, username, password):
        query = "SELECT id FROM users WHERE username=%s AND password=%s"
        result = self.fetch(query, (username, password))

        if result:
            self.__current_user_id = result[0][0]
            print("Login successful!")
            return True
        else:
            print("Invalid credentials!")
            return False

    def get_user_id(self):
        return self.__current_user_id


# ------------------ INHERITANCE ------------------
class ContactBook(User):
    def __init__(self):
        super().__init__()

    def add_contact(self, name, phone, email):
        query = "INSERT INTO contacts (user_id, name, phone, email) VALUES (%s,%s,%s,%s)"
        self.execute(query, (self.get_user_id(), name, phone, email))
        print("Contact added!")

    def view_contacts(self):
        query = "SELECT name, phone, email FROM contacts WHERE user_id=%s"
        contacts = self.fetch(query, (self.get_user_id(),))

        for c in contacts:
            self.display_contact(c)

    def search_contact(self, name):
        query = "SELECT name, phone, email FROM contacts WHERE user_id=%s AND name LIKE %s"
        contacts = self.fetch(query, (self.get_user_id(), '%' + name + '%'))

        for c in contacts:
            self.display_contact(c)

    def delete_contact(self, name):
        query = "DELETE FROM contacts WHERE user_id=%s AND name=%s"
        self.execute(query, (self.get_user_id(), name))
        print("Deleted!")


# ------------------ POLYMORPHISM ------------------
class AdvancedContactBook(ContactBook):
    def display_contact(self, contact):
        print(f"Name: {contact[0]}, Phone: {contact[1]}, Email: {contact[2]}")


# ------------------ MAIN PROGRAM ------------------
def main():
    app = AdvancedContactBook()

    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            u = input("Username: ")
            p = input("Password: ")
            app.register(u, p)

        elif choice == "2":
            u = input("Username: ")
            p = input("Password: ")

            if app.login(u, p):
                while True:
                    print("\n1.Add 2.View 3.Search 4.Delete 5.Logout")
                    ch = input("Choice: ")

                    if ch == "1":
                        n = input("Name: ")
                        ph = input("Phone: ")
                        em = input("Email: ")
                        app.add_contact(n, ph, em)

                    elif ch == "2":
                        app.view_contacts()

                    elif ch == "3":
                        name = input("Search: ")
                        app.search_contact(name)

                    elif ch == "4":
                        name = input("Delete name: ")
                        app.delete_contact(name)

                    elif ch == "5":
                        break

        elif choice == "3":
            break


main()
