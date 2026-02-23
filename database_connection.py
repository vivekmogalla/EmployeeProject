# connectivity to the postgresql database
# install psycopg2-binary
import psycopg2

try:
    connection = psycopg2.connect(
        host='localhost',
        database='Employee',
        user='postgres',
        password='postgres',
        port="5432"
    )
    cursor = connection.cursor()
    print("Connected to PostgreSQL successfully")

    # Create Table
    create_table_query = """
       CREATE TABLE IF NOT EXISTS employees (
           id SERIAL PRIMARY KEY,
           name VARCHAR(100),
           email VARCHAR(100),
           salary NUMERIC
       );
       """
    cursor.execute(create_table_query)
    connection.commit()

    # Insert Record
    insert_query = """
        INSERT INTO employees (name, email, salary)
        VALUES (%s, %s, %s)
        RETURNING id;
        """

    cursor.execute(insert_query, ("Vivek", "vivek@example.com", 50000))
    inserted_id = cursor.fetchone()[0]
    connection.commit()

    print(f"Inserted employee with ID: {inserted_id}")

    # Update Record
    update_query = """
      UPDATE employees
      SET salary = %s
      WHERE id = %s;
      """

    cursor.execute(update_query, (60000, inserted_id))
    connection.commit()

    print("Salary updated successfully!")

    # Select Record
    select_query = """
       SELECT * FROM employees WHERE id = %s;
       """

    cursor.execute(select_query, (inserted_id,))
    record = cursor.fetchone()

    print("Fetched Record:", record)
    #
    # # Delete Record
    # delete_query = """
    #     DELETE FROM employees WHERE id = %s;
    #     """
    #
    # cursor.execute(delete_query, (inserted_id,))
    # connection.commit()
    #
    # print("Record deleted successfully!")

    # Close cursor and connection
    cursor.close()
    connection.close()


except Exception as error:
    print("Error while connecting:", error)
