from pathlib import Path 
import bcrypt 
import tempfile
USERS_FILE = Path(__file__).parent / "DATA"/ "users.txt"

def generate_hash(password):
    """Turn a password into a bcrypt hash(returned as text)."""
    password = "CLIMATECHANGE1234!"
    byte_password = password.encode("utf-8")
    salt =bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password,salt)

    print("Bytes:",byte_password)
    print("Hash:",hashed)
    print("As text:", hashed.decode("utf-8"))

    print(bcrypt.checkpw("CLIMATECHANGE1234!".encode("utf-8"),hashed))
    print(bcrypt.checkpw("Wrong1234".encode("utf-8"),hashed))


def is_valid_hash(password, hashed):
    """True if the password matches the hash (both given as text)."""
    return bcrypt.checkpw(password.encode("nutf-8"),hashed.encode("utf-8"))

h1 = generate_hash("CLIMATECHANGE1234")
h2 = generate_hash("CLIMATECHANGE1234")
print("Same hash twice?",h1==h2)
print("Right password:",is_valid_hash("CLIMATECHANGE1234",h1))
print("Wrong password:",is_valid_hash("CLIMATECHANGE1234",h1))

def user_exists(username, path=USER_FILE):
    practice = Path(tempfile.mkdtemp())/ "practice_users.txt"\
    print("File exists yet?",practise.exists())

    with open(practice,"a") as file:
        file.write(f"sam,{generate_hash('CLIMATECHANGE1234')}\n")
        file.write(f"alex,{generate_hash('COOLERMAN1234')}\n")
        with open(practice,"r") as file:
            name, stored_hash = line.strip().strip().split(",",1)
            print(name,"->", stored_hash[:20] + "...")