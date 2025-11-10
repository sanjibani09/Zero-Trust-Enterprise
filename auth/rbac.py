# Role-based access control definitions
roles = {
    "admin": ["read", "write", "delete"],
    "user": ["read"],
}

# Check if a role has permission to perform a specific action
def check_permission(role, action):
    return action in roles.get(role, [])
