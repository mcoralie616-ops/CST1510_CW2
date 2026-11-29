import sqlite3
from pathlib import Path

#define the path to the database file (DATA/app.db)
DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"

def connect_database(path=DB_PATH):
    """Open the database file (it is created if it does not exist) and return the connection."""
    #Ensure the DATA directionary exists before to create the database
    path.parent.mkdir(exist_ok=True)
    #Connect to the SQLite database
    return sqlite3.connect(path)