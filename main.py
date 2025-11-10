from auth.mfa import generate_mfa_secret, get_otp, verify_otp
from auth.rbac import check_permission
from iam.identity_verification import register_user, verify_user, get_user_role
from network.internal_service import access_internal_data
from network.external_service import access_public_data

print("\n🔐 === Zero Trust Enterprise Security Simulation ===\n")

# Step 1: Register users
register_user("alice", "securePass", "admin")
register_user("bob", "userPass", "user")

# Step 2: Create MFA secrets for each user (store once)
mfa_secrets = {
    "alice": generate_mfa_secret(),
    "bob": generate_mfa_secret()
}

# Print the secrets for testing (in production, you wouldn't)
print("[INFO] MFA secret for Alice:", mfa_secrets["alice"])
print("[INFO] MFA secret for Bob:", mfa_secrets["bob"])
print()

# Step 3: Simulate login
username = input("Enter username: ").strip()
password = input("Enter password: ").strip()

if verify_user(username, password):
    print("✅ Password verified.")

    secret = mfa_secrets.get(username)
    if not secret:
        print("❌ No MFA secret found for this user.")
    else:
        otp = get_otp(secret)
        print(f"[DEBUG] (For testing) Generated OTP for {username}: {otp}")

        user_otp = input("Enter your OTP: ").strip()
        if verify_otp(secret, user_otp, valid_window=1):
            print("✅ MFA verification successful.")

            role = get_user_role(username)
            print(f"User '{username}' logged in with role: {role}\n")

            # Public and internal data access
            print("🌐 Accessing Public Data...")
            print(access_public_data())

            print("\n🔒 Accessing Internal Data...")
            if check_permission(role, "read"):
                print(access_internal_data(role, "read"))
            else:
                print("❌ Access Denied: Insufficient permissions.")
        else:
            print("❌ MFA verification failed. Access denied.")
else:
    print("❌ Invalid credentials. Access denied.")
