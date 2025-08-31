"""
Simple Authentication and Access Control Demo

This script simulates a login system with two roles: admin and user.
It demonstrates access control by allowing only certain roles to perform specific actions.

CIA Triad: This script demonstrates Confidentiality by ensuring only authorized roles can access certain functions.
"""

# Hardcoded users and roles
db = {
    'alice': 'admin',
    'bob': 'user'
}

# Simulate login
username = input("Enter username (alice or bob): ").strip()
role = db.get(username)

if not role:
    print("Login failed: Unknown user.")
    exit()
else:
    print(f"Login successful! Welcome, {username} ({role})")

def admin_action():
    print("Admin action performed! Only admins can do this.")

def user_action():
    print("User action performed! Only users can do this.")

# Simulate protected actions
print("\nChoose an action:")
print("1. Admin-only action")
print("2. User-only action")
choice = input("Enter 1 or 2: ").strip()

if choice == '1':
    if role == 'admin':
        admin_action()
    else:
        print("Access denied: Only admins can perform this action.")
elif choice == '2':
    if role == 'user':
        user_action()
    else:
        print("Access denied: Only users can perform this action.")
else:
    print("Invalid choice.")
