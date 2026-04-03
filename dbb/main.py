import psycopg2
import csv

# connection
conn = psycopg2.connect(
    dbname="mydb",
    user="postgres",
    password="13071307",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

# 1. create table
cur.execute("""
CREATE TABLE IF NOT EXISTS phonebook (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(255),
    phone VARCHAR(20) UNIQUE
);
""")
conn.commit()


# 2. insert from CSV
def insert_from_csv():
    with open("contacts.csv", 'r') as f:
        reader = csv.reader(f)
        for name, phone in reader:
            cur.execute(
                """
                INSERT INTO phonebook (first_name, phone)
                VALUES (%s, %s)
                ON CONFLICT (phone) DO NOTHING
                """,
                (name, phone)
            )
    conn.commit()
    print("CSV inserted")


# 3. insert from console
def insert_from_console():
    name = input("Enter name: ")
    phone = input("Enter phone: ")

    cur.execute(
        """
        INSERT INTO phonebook (first_name, phone)
        VALUES (%s, %s)
        ON CONFLICT (phone) DO NOTHING
        """,
        (name, phone)
    )
    conn.commit()
    print("Contact added")


# 4. update contact (name or phone)
def update_contact():
    choice = input("Update 1-name or 2-phone: ")

    if choice == "1":
        phone = input("Enter phone: ")
        new_name = input("Enter new name: ")
        cur.execute(
            "UPDATE phonebook SET first_name=%s WHERE phone=%s",
            (new_name, phone)
        )

    elif choice == "2":
        name = input("Enter name: ")
        new_phone = input("Enter new phone: ")
        cur.execute(
            "UPDATE phonebook SET phone=%s WHERE first_name=%s",
            (new_phone, name)
        )

    conn.commit()
    print("Updated")


# 5. query contacts (filters)
def query_contacts():
    choice = input("Search 1-name or 2-phone prefix: ")

    if choice == "1":
        name = input("Enter name: ")
        cur.execute(
            "SELECT * FROM phonebook WHERE first_name ILIKE %s",
            (f"%{name}%",)
        )

    elif choice == "2":
        prefix = input("Enter prefix: ")
        cur.execute(
            "SELECT * FROM phonebook WHERE phone LIKE %s",
            (prefix + "%",)
        )

    rows = cur.fetchall()
    for r in rows:
        print(r)


# 6. delete contact
def delete_contact():
    choice = input("Delete 1-name or 2-phone: ")

    if choice == "1":
        name = input("Enter name: ")
        cur.execute("DELETE FROM phonebook WHERE first_name=%s", (name,))
    elif choice == "2":
        phone = input("Enter phone: ")
        cur.execute("DELETE FROM phonebook WHERE phone=%s", (phone,))

    conn.commit()
    print("Deleted")


#  MENU (ONLY 5 OPTIONS)
while True:
    print("\n1 - Insert from CSV")
    print("2 - Insert from console")
    print("3 - Update contact")
    print("4 - Query contacts")
    print("5 - Delete contact")
    print("0 - Exit")

    choice = input("Choose option: ")

    if choice == "1":
        insert_from_csv()

    elif choice == "2":
        insert_from_console()

    elif choice == "3":
        update_contact()

    elif choice == "4":
        query_contacts()

    elif choice == "5":
        delete_contact()

    elif choice == "0":
        break


cur.close()
conn.close()
