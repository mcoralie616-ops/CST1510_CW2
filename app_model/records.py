import pandas as pd
#the name of the table in the SQLite database
TABLE = "records"

def load_csv(conn, csv_path):
    """Copy the CSV file (earthquakes) into the records table."""
    #read the CSV file into a Pandas DataFrame
    df = pd.read_csv(csv_path)
    df.to_sql(TABLE, conn, if_exists="replace", index=False)
    return len(df)

def get_columns(conn):
    """The column names of the records table."""
    cur = conn.cursor()
    #LIMIT 0 means "don't give any data, just the column strucure"
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")
    #cur.description holde the metadata; column[0] extracts just the name 
    return [column[0] for column in cur.description]

def get_all_records(conn):
    """Every row as a table, with row_id column at the front."""
    return pd.read_sql(f"SELECT rowid AS row_id, * FROM {TABLE}", conn)

def count_records(conn):
    """Returns the total number of earthquake records."""
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")
    return cur.fetchone()[0]