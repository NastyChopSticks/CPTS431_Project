import psycopg2


def connect_database():
    return psycopg2.connect(
        host="localhost",
        database="app_db",
        user="app_user",
        password="ExamplePassword123"
    )


if __name__ == "__main__":
    connection = connect_database()
    print("Connected to database")
    connection.close()