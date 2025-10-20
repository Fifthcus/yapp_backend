import psycopg2
from variables import env_vars

def connect_to_db(query, fetch_type="one"):
    try:
        #connect to db
        db_connection = psycopg2.connect(
            database=env_vars["DB_NAME"],
            user=env_vars["DB_USER"],
            password=env_vars["DB_PASSWORD"],
            host=env_vars["DB_HOST"],
            port=env_vars["DB_PORT"],
        )
        print("Successfully connected to the database.")
        #create cursor and execute query
        db_cursor = db_connection.cursor()
        db_cursor.execute(query=query)
        if fetch_type == "one":
            result = db_cursor.fetchone()
        elif fetch_type == "many":
            result = db_cursor.fetchmany()
        elif fetch_type == "none":
            result = None

        #commit transaction
        db_connection.commit()
        print("Query executed successfully.")

        return result
    except psycopg2.Error as error:
        print(error)
        print(f"""
            Could not connect to PostgreSQL database.
            {error.pgcode}
            {error.pgerror}
        """)
        if db_connection:
            db_connection.rollback()
            print("Query execution failed and successfully rolled back.")

        return None
    finally:
        #close cursor
        if db_cursor:
            db_cursor.close()
        if db_connection:
            db_connection.close()
        print("Successfully disconnected from the database.")