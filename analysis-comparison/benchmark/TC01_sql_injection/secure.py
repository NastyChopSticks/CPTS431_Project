import sqlite3


def authenticate(username, password):
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()

        query = (
            "SELECT * FROM users "
            "WHERE username = ? AND password = ?"
        )

        cursor.execute(query, (username, password))

        return cursor.fetchone() is not None


if __name__ == "__main__":
    username = input("Username: ")
    password = input("Password: ")

    if authenticate(username, password):
        print("Login successful")
    else:
        print("Invalid credentials")