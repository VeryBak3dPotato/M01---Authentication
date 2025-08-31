# Simple Authentication and Access Control Demo

This is a basic Python script that demonstrates authentication, user roles, and access control.

## Features
- Simulated login with hardcoded username and role
- Two roles: `admin` and `user`
- Two protected actions: one only for admin, one only for user
- Simple logic to show access control

## CIA Triad Explanation
This app demonstrates **Confidentiality** by restricting access to certain actions based on user roles. Only authorized users (with the correct role) can perform specific actions, ensuring that sensitive operations are not accessible to everyone.

## How to Run
1. Make sure you have Python installed (version 3.x).
2. Run the script:
   ```
   python auth_demo.py
   ```
3. Follow the prompts to simulate login and try accessing the protected actions.

---

**Note:** This is a demonstration only. Do not use hardcoded credentials or roles in production systems.
