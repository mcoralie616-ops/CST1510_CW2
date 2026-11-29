from pathlib import Path
from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import migrate_users_file
from app_model.records import load_csv, count_records

DATA_FOLDER = Path(__file__).parent / "DATA"

if __name__ == "__main__":
    # 1. Connect and create the users table
    conn = connect_database()
    create_user_table(conn)
    print("Database connected and users table created!")

    # 2. Load the EARTHQUAKES (This creates the 'records' table)
    csv_file = DATA_FOLDER / "raw.csv"
    if csv_file.exists():
        load_csv(conn, csv_file)
        print(f"Successfully loaded {count_records(conn)} earthquakes into the database!")
    else:
        print("DATA/raw.csv not found. Run fetch_data.py first.")

    # 3. Migrate your old USERS from Week 9
    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")
    print(f"Moved {moved} user(s) from users.txt into the users table.")
    
    conn.close()