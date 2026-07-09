# Task 3 – Secure Coding Review (Explanation)

This task demonstrates the importance of secure coding by comparing an insecure login application with a secure implementation. The objective is to identify security vulnerabilities and apply secure coding practices to reduce potential risks.

### Working of the Insecure Login Program

1. The program asks the user to enter a username and password.
2. The entered credentials are directly compared with values stored in the source code.
3. If both values match, the user is logged in; otherwise, access is denied.

### Working of the Secure Login Program

1. The program prompts the user to enter a username and password.
2. The username is validated to ensure it meets the allowed length.
3. The entered password is converted into a SHA-256 hash.
4. The generated hash is compared with the stored password hash instead of comparing plaintext passwords.
5. If authentication is successful, the user is granted access.
6. If the login fails, the attempt counter is increased.
7. After three unsuccessful attempts, the account is locked to prevent brute-force attacks.

### Understanding the Output

* **"Login successful"** indicates that the entered credentials are valid.
* **"Invalid credentials"** indicates that the username or password is incorrect.
* **"Invalid username length"** indicates that the entered username exceeds the allowed limit.
* **"Account locked. Too many failed attempts."** indicates that the maximum number of login attempts has been reached.

### Purpose of the Security Review

The insecure version is reviewed to identify common security weaknesses such as hardcoded credentials, plaintext password storage, lack of input validation, and unlimited login attempts. The secure version demonstrates how these vulnerabilities can be mitigated using password hashing, input validation, and login attempt restrictions.

This comparison highlights the importance of secure coding practices in protecting applications against common cyber threats and improving the overall security of software systems.

