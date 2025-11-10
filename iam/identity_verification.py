import bcrypt

# In-memory user database (for demo purpose)
users = {}

# Register a new user with hashed password
def register_user(username, password, role):
    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    users[username] = {"password": hashed_pw, "role": role}
    print(f"User '{username}' registered successfully with role '{role}'.")

# Verify login credentials
def verify_user(username, password):
    user = users.get(username)
    if not user:
        return False
    return bcrypt.checkpw(password.encode(), user["password"])

# Get user role
def get_user_role(username):
    return users.get(username, {}).get("role", None)
