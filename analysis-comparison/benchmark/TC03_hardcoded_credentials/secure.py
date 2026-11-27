import psycopg2
import os


def connect_database():
    return psycopg2.connect(
        host="localhost",
        database="app_db",
        user="app_user",
        password=os.environ["DB_PASSWORD"]
    )


if __name__ == "__main__":
    connection = connect_database()
    print("Connected to database")
    connection.close()