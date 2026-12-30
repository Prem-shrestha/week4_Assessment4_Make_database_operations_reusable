import psycopg2


# Database Connection
def connect_database():

    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="Data 2",
        user="postgres",
        password="prem123"
    )

    print("Database Connected Successfully!")

    return conn


# 1. Get All Rides
def get_all_rides(cursor):

    cursor.execute("""
        SELECT *
        FROM rides
        ORDER BY ride_id;
    """)

    return cursor.fetchall()


# 2. Get Completed Rides
def get_completed_rides(cursor):

    cursor.execute("""
        SELECT *
        FROM rides
        WHERE ride_status = %s
        ORDER BY ride_id;
    """, ("completed",))

    return cursor.fetchall()


# 3. Insert New Ride
def insert_ride(cursor, conn, ride_id, driver_name, fare_amount, ride_status):

    cursor.execute("""
        INSERT INTO rides
        (ride_id, driver_name, fare_amount, ride_status)
        VALUES (%s, %s, %s, %s);
    """, (ride_id, driver_name, fare_amount, ride_status))

    conn.commit()

    return "Ride inserted successfully!"


# 4. Update Ride Fare
def update_ride(cursor, conn, ride_id, new_fare):

    cursor.execute("""
        UPDATE rides
        SET fare_amount = %s
        WHERE ride_id = %s;
    """, (new_fare, ride_id))

    updated_rows = cursor.rowcount

    conn.commit()

    return updated_rows


# 5. Delete Ride
def delete_ride(cursor, conn, ride_id):

    cursor.execute("""
        DELETE FROM rides
        WHERE ride_id = %s;
    """, (ride_id,))

    deleted_rows = cursor.rowcount

    conn.commit()

    return deleted_rows


# Main Function
def main():

    conn = None
    cursor = None

    try:

        # Database Connection
        conn = connect_database()
        cursor = conn.cursor()

        # 1. Get All Rides
        print("\n--- All Rides ---")

        rides = get_all_rides(cursor)

        for ride in rides:
            print(ride)

        print("Total rides:", len(rides))


        # 2. Get Completed Rides
        print("\n--- Completed Rides ---")

        completed_rides = get_completed_rides(cursor)

        for ride in completed_rides:
            print(ride)

        print("Total completed rides:", len(completed_rides))


        # 3. Insert New Ride
        print("\n--- Insert Ride ---")

        message = insert_ride(
            cursor,
            conn,
            999999,
            "Test Driver",
            300,
            "completed"
        )

        print(message)


        # 4. Update Ride Fare
        print("\n--- Update Ride ---")

        updated = update_ride(
            cursor,
            conn,
            999999,
            500
        )

        if updated > 0:
            print("Ride fare updated successfully!")
        else:
            print("Ride not found!")


        # 5. Delete Ride
        print("\n--- Delete Ride ---")

        deleted = delete_ride(
            cursor,
            conn,
            999999
        )

        if deleted > 0:
            print("Ride deleted successfully!")
        else:
            print("Ride not found!")


        print("\nAll database operations completed successfully!")


    except Exception as e:

        print("\nDatabase Error:", e)

        if conn is not None:
            conn.rollback()

        print("Transaction rolled back.")


    finally:

        if cursor is not None:
            cursor.close()
            print("Cursor closed.")

        if conn is not None:
            conn.close()
            print("Database connection closed.")


# Run Program
if __name__ == "__main__":
    main()

