🔐 Zero Trust Architecture for Enterprise Security
🧩 Overview

This project demonstrates a Zero Trust Security Framework that implements the principle of

“Never Trust, Always Verify.”

It focuses on secure authentication, access control, micro-segmentation, and encryption to simulate an enterprise-grade environment that mitigates both insider and external threats.

🎯 Project Objectives

Understand and apply Zero Trust principles.

Implement secure authentication models like MFA (Multi-Factor Authentication) and RBAC (Role-Based Access Control).

Simulate enterprise micro-segmentation using Docker containers.

Secure communication using TLS/HTTPS encryption.

Test system robustness through insider and external threat simulations.

🧰 Tools & Technologies
Category	Tools Used
Programming Language	Python 3
Libraries	Flask, pyotp, bcrypt, requests
Virtualization	Docker, Docker Compose
Security	OpenSSL (for SSL Certificates)
Editor	Visual Studio Code
OS	Windows 10/11
⚙️ System Architecture
 ┌───────────────────────────────┐
 │         User Layer            │
 │ (Alice, Bob, Eve - simulated) │
 └──────────────┬────────────────┘
                │
                ▼
 ┌───────────────────────────────┐
 │ Identity & Access Management  │
 │  • Password Hashing (bcrypt)  │
 │  • MFA (pyotp - OTP codes)    │
 │  • RBAC (Role Permissions)    │
 └──────────────┬────────────────┘
                │
                ▼
 ┌───────────────────────────────┐
 │ Network Micro-Segmentation    │
 │  • Docker Networks            │
 │  • Secure DB (internal zone)  │
 │  • App Container (user zone)  │
 └──────────────┬────────────────┘
                │
                ▼
 ┌───────────────────────────────┐
 │ Encrypted Communication (TLS) │
 │  • Flask HTTPS Server         │
 │  • Self-Signed Certificate    │
 └───────────────────────────────┘

🧠 Core Concepts Implemented
Concept	Description
Zero Trust Principle	“Never trust, always verify” — every request is authenticated and authorized.
MFA (Multi-Factor Authentication)	Time-based OTP verification using pyotp.
RBAC (Role-Based Access Control)	Role policies ensure only authorized roles can perform actions.
Micro-Segmentation	Docker container isolation between app and secure DB.
Encryption (TLS)	Flask HTTPS server using self-signed certificates.
Threat Simulation	Insider and external attack attempts tested via scripts.
📁 Project Structure
ZeroTrustEnterprise/
│
├── auth/
│   ├── mfa.py
│   ├── rbac.py
│
├── iam/
│   ├── identity_verification.py
│
├── network/
│   ├── internal_service.py
│   ├── external_service.py
│   ├── secure_api.py          ← HTTPS Flask API
│
├── test/
│   ├── threat_simulation.py
│
├── docker/
│   ├── Dockerfile.app
│   ├── Dockerfile.db
│   └── docker-compose.yml
│
├── certs/
│   ├── server.crt
│   ├── server.key
│
├── main.py
├── requirements.txt
└── README.md

🔑 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/<your-username>/ZeroTrustEnterprise.git
cd ZeroTrustEnterprise

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run Main Simulation
python main.py

🧱 Docker Simulation (Micro-Segmentation)

To demonstrate Zero Trust container isolation:

Navigate to the Docker folder:

cd docker


Build and launch containers:

docker-compose up --build


Verify network segmentation:

docker exec -it zero_trust_app ping secure_db


✅ App container can access internal DB.
❌ External containers cannot (demonstrates Zero Trust isolation).

🔒 Run Secure API (Encryption)

To simulate encrypted communication:

Generate self-signed SSL certificate (already done):

openssl req -x509 -newkey rsa:2048 -keyout certs/server.key -out certs/server.crt -days 365 -nodes -subj "/CN=localhost"


Run secure HTTPS Flask API:

python network/secure_api.py


Open in browser:

https://localhost:5000


If you see a browser warning “Connection isn’t private,” click Advanced → Proceed (it’s self-signed).

🧪 Threat Simulation

You can simulate insider and external attacks:

python test/threat_simulation.py


Expected Output:

🧑‍💼 Insider Threat: Access denied (RBAC enforced)
🕵️ External Threat: Login blocked (Invalid credentials)
✅ Threat Simulation Complete

📊 Results Summary
Feature	Description	Status
Password Hashing	bcrypt used for secure credentials	✅
Multi-Factor Authentication	OTP verified successfully	✅
RBAC Enforcement	Admin/user role separation	✅
Docker Micro-Segmentation	Isolated container networks	✅
HTTPS Encryption	TLS with self-signed certificate	✅
Threat Simulations	Insider + external attack blocked	✅
📘 Future Enhancements

Integrate Keycloak for centralized IAM.

Replace self-signed certs with Let’s Encrypt CA.

Add Intrusion Detection & Logging using ELK Stack.

Deploy on Kubernetes with Service Mesh for enterprise-grade Zero Trust.

🧑‍💻 Author

Sanjibani Paul
B.E. in Computer Science (AIML)
Chandigarh University

🏁 Conclusion

This project successfully demonstrates the principles of Zero Trust Architecture — ensuring that no entity (internal or external) is trusted by default.
Through authentication, MFA, RBAC, network segmentation, and encryption, the system achieves strong enterprise security resilience.