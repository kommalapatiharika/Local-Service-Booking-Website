
import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL password: ")

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="local_service_booking"
    )

    if connection.is_connected():
        print("MySQL Connected Successfully!")

        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE()")

        print("Database:", cursor.fetchone()[0])

        cursor.close()
        connection.close()

except mysql.connector.Error as error:
    print("Database connection failed:", error)
