import mysql.connector
from mysql.connector import Error
from getpass import getpass

def connect_and_execute():
    # Take database credentials from the user securely
    host = input("Enter database host (e.g., localhost): ")
    database = input("Enter database name: ")
    user = input("Enter username: ")
    password = getpass("Enter password: ")  # hides input for security

    try:
        # Connect to the database
        connection = mysql.connector.connect(
            host=host, 
            database=database, 
            user=user, 
            password=password
        )

        if connection.is_connected():
            print(f"Connected to database '{database}' successfully.")

            cursor = connection.cursor()

            # Take the SQL query as input
            query = input("Enter the SQL query to execute: ")

            # Execute the query
            cursor.execute(query)

            # If the query returns rows, fetch and display them
            if cursor.with_rows:
                rows = cursor.fetchall()
                # Display the results
                print("Query Results:")
                for row in rows:
                    print(row)
            else:
                # For queries like INSERT/UPDATE/DELETE
                connection.commit()
                print(f"Query executed successfully, {cursor.rowcount} rows affected.")

            cursor.close()

    except Error as e:
        print(f"Error while connecting or executing query: {e}")

    finally:
        if connection.is_connected():
            connection.close()
            print("Database connection closed.")

if __name__ == "__main__":
    connect_and_execute()
