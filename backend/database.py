import os

import mysql.connector


def get_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "Something"),
        database=os.getenv("DB_NAME", "student_performance"),
        port=int(os.getenv("DB_PORT", "3306")),
    )

    return connection


def test_connection():
    try:
        connection = get_connection()

        if connection.is_connected():
            print("MySQL connection successful!")

        connection.close()

    except mysql.connector.Error as error:
        print("MySQL connection failed:", error)


if __name__ == "__main__":
    test_connection()
