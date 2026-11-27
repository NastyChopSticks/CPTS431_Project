import sqlite3

def authenticate(username, password):
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()

        query = (
            f"select * FROM users "
            f"WHERE username = '{username}' "
            f"AND password = '{password}"
        )
        cursor.execute(query)

        return cursor.fetchone() is not none

if __name__ == "__main__":
    username = input("Username: ")
    password = input("Password: ")

    if authenticate(username, password):
        print("Login successful")
    else:
        print("Invalid credentials")