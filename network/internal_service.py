def access_internal_data(role, action):
    # Simulate access to confidential HR or finance data
    if role == "admin" and action == "read":
        return "✅ Sensitive HR data accessed successfully."
    elif role == "admin" and action == "write":
        return "✅ Data updated successfully in internal system."
    else:
        return "❌ Access Denied: You do not have permission to perform this action."
