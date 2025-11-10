import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from iam.identity_verification import verify_user
from auth.rbac import check_permission
from network.internal_service import access_internal_data

print("\n🚨 === Zero Trust Threat Simulation ===\n")

# 1️⃣ Insider Threat Simulation (Bob trying admin access)
print("🧑‍💼 Simulating Insider Threat: Bob (role=user) trying to access admin data...")
if verify_user("bob", "userPass"):
    if check_permission("user", "read"):
        print("✅ Bob can access basic resources (normal user privileges).")
    else:
        print("❌ Bob denied from internal data as expected.")
else:
    print("❌ Authentication failed — Bob not verified.")

print("\n------------------------------------------\n")

# 2️⃣ External Threat Simulation (Eve trying to hack login)
print("🕵️ Simulating External Threat: Eve attempting login with wrong credentials...")
if verify_user("eve", "wrongPass"):
    print("❌ ALERT: Unauthorized access should not be possible!")
else:
    print("✅ Access blocked — Eve could not authenticate (Zero Trust successful).")

print("\n✅ Threat Simulation Complete.")
