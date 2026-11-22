from pathlib import Path 
import bcrypt 

USERS_FILE = Path(__file__).parent / "DATA"/ "users.txt"


# --- Hashing Functions ---
def generate_hash(password):
    """Turn a password into a bcrypt hash(returned as text)."""
     
    byte_password = password.encode("utf-8")
     # Generate a random salt (makes every hash unique, even for the same password)
    salt =bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password,salt)
    return hashed.decode("utf-8")

def is_valid_hash(password, hashed):
    """True if the password matches the hash (both given as text)."""
    return bcrypt.checkpw(password.encode("utf-8"),hashed.encode("utf-8"))

# --- File Reading Functions ---
def user_exists(username, path=USERS_FILE):
    """True if this username is already in the file."""
    if not path.exists():
        return False
    with open(path, "r") as file:
        for line in file:
            stored_name, _ = line.strip().split(",", 1)
            if stored_name.lower() == username.lower():
                return True
    return False

def register_user(username,password,path=USERS_FILE):
  """Add a new user. Returns (True or False, a message)."""
  username = username.strip()
  if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."
  if len(password) < 8:
        return False, "Password must be at least 8 characters."
  if user_exists(username, path):
        return False, "That username is already taken."
  if not any(c.isdigit() for c in password):
      return False, "Password needs at least one number."
  if not any(c.isupper() for c in password):
      return False, "Password needs at least one capital letter"
  if len(password.encode("utf-8")) > 72:
      return False,"Password is too long (max 72 charaxters)."
  
  path.parent.mkdir(exist_ok=True)
  with open(path, "a") as file:
        file.write(f"{username},{generate_hash(password)}\n")
        return True, "Registered. You can log in now."

  
def read_user(path=USERS_FILE):
    """Return a dictionary {username: hash}."""
    users = {}
    if not path.exists():
        return users 
    with open(path, "r", encoding="utf-8") as f:
        for line in f:  # Fixed: use 'line', not 'l'
            line = line.strip()
            if "," not in line:
                continue
            # Fixed: use split(",") to separate the name and the hash
            name, hashed = line.split(",", 1) 
            users[name.lower()] = hashed 
    return users
  


def login_user(username, password, path=USERS_FILE):
    """Check a username and password. Returns (True or False, a message)."""
    if path.exists():
        with open(path, "r") as file:
            for line in file:
                
                stored_name, stored_hash = line.strip().split(",", 1)
                stored_hash = stored_hash.strip() 
                
                if stored_name.lower() == username.strip().lower():
                    if is_valid_hash(password, stored_hash):
                        return True, "Welcome back!"
                    else:
                        return False, "Wrong password."
                        
  
    return False, "Wrong username or password."
def main():
    """A small menu to try it out."""
    while True:
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("> ")
        
        if choice == "3":
            print("Goodbye!")
            break
            
        if choice in ("1", "2"):
            name = input("Username: ")
            password = input("Password: ")
            
            if choice == "1":
                ok, message = register_user(name, password)
            else:
                ok, message = login_user(name, password)
                
        
            print(("OK: " if ok else "NO: ") + message)


if __name__ == "__main__":
    main()
print(read_user())