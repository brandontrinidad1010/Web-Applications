# Secure Web Application Project

##  Overview
This project demonstrates common web application vulnerabilities and how they can be mitigated using secure coding practices. The system includes a vulnerable web application, attack scripts, and a secured version of the application.

The project focuses on:
- SQL Injection attacks
- Brute force authentication attacks
- Secure coding techniques to prevent these vulnerabilities


Note: The application runs locally. After starting the server, access it using http://127.0.0.1:5000 in your browser.


---
## Run the Vulnerable System

(ASSUME YOU KNOW THE USERNAME, which is ADMIN)

 1. Run the webapp1.py file

 2. Go to the browser --> http://127.0.0.1:5000

 3. Login Page should appear showing Username: and Password:

 4. A normal login for this page is:
 Username: admin
 Password: 1234

 5. To use a manual SQL Injection you enter: ' OR 1=1 -- in both Username and Password

 6. It should say Login Succesful!

 7. Next run the sql_injection1.py file, Click on the dropdown button next to run, Click on --> "Run Python File in Dedicated Terminal

 When you run the sql_injection1.py file it shoud say "Login Successful" in the terminal!

 8. Run the brute_force1.py file. Click on the dropdown button next to run, Click on --> "Run Python File in Dedicated Terminal

 The brute force finds the password which is: 1234

 9. You are now able to login since you know the password.

 10. Login Successful! Appears

 
## Run the Secured System

 1. Make sure the webapp1.py is not running. Close it out if it is.

 2. Run the secure_app1.py file

 3. Go to browser: http://127.0.0.1:5000

 4. Secure Login Page should appear with Username: and Password:

 5. If you try ' OR 1=1 -- in both Username and Password it will appear as Login Failed.

 6. If you try logging in with more than 3 times, the page will appear as "Too many failed attempts. Try again later."

 7. Run the sql_injection1.py file, Click on the dropdown button next to run, Click on --> "Run Python File in Dedicated Terminal

 When you run the sql_injection1.py file it should say "Login File" in the terminal!

 8. Run the brute_force1.py file, Click on the dropdown button next to run, Click on --> "Run the Python File in Dedicated Terminal

 When you run the brute_force1.py file it should say
 [FAILED] Tried: 123
 [FAILED] Tried: admin
 [FAILED] Tried: password
 [FAILED] Tried: 1234
 [FAILED] Tried: test


##  Requirements

Install the required dependencies:

```bash
pip install -r requirements.txt


