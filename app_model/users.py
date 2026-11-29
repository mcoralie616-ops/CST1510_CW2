import sqlite3
import bcrypt

def generate_hash(password):
    """Turn a password into a bcrypt hash(returned as text)."""
    #bcrypt requires bytes, so we encode the string to utf-8
    #Then we decode the hash back to a string so it can be saved in SQLite as TEXT
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))

def add_user(conn, username, password_hash, role="user"):
    """INSERT one user into the database."""
    cur = conn.cursor()
    #Using "?" placeholder prevents SQL injection attacks
    cur.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", (username, password_hash, role))
    conn.commit()

def get_user(conn, username):
    """SELECT one user from the database."""
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cur.fetchone()
#------WEEK 9 VALIDATIONS CHECKS------
def register_user(conn, username, password):
    """Add a new user with YOUR Week 9 upgrades."""
    username = username.strip()
    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if not any(c.isdigit() for c in password):
        return False, "Password needs at least one number."
    if not any(c.isupper() for c in password):
        return False, "Password needs at least one capital letter."
    #-----DATABASE INSERTION-----
    try:
        add_user(conn, username, generate_hash(password))
        return True, "Registered. You can log in now."
    except sqlite3.IntegrityError:
        #This catches the error if the UNIQUE constraints fails (username taken)
        return False, "That username is already taken."

def login_user(conn, username, password):
    """Check a username and password."""
    user = get_user(conn, username.strip())
    if user is not None:
        if is_valid_hash(password, user[2]):
            return True, "Welcome back!"
    return False, "Wrong username or password."

def migrate_users_file(conn, path):
    """Copy users from Week 9 text file into the database."""
    if not path.exists():
        return 0 
    added = 0 
    with open(path, "r") as file:
        for line in file:
            name, password_hash = line.strip().split(",", 1)
            if get_user(conn, name) is None:
                add_user(conn, name, password_hash)
                added += 1
    return added 