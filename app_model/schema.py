def create_user_table(conn):
    """Create the users table if it is not there yet."""
    cur = conn.cursor()
    #CREATE TABLE IF NOT EXISTS prevents errors if the table is already there.
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role          TEXT DEFAULT 'user'
        )
    """)
    #save (commit) the changes to thr databases
    conn.commit()