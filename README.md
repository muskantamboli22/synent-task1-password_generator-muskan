# synent-task1-password_generator-muskan
# Password Generator CLI

This project is a simple **Password Generator CLI application** developed using Python.

The main objective of this task is to generate a strong random password using different types of characters.

# Objective

To create a Python-based command-line application that generates a random password containing:

* Uppercase letters
* Lowercase letters
* Numbers
* Special characters

# Features

* Takes password length from the user
* Generates random characters
* Includes uppercase letters
* Includes lowercase letters
* Includes numbers
* Includes special characters
* Uses `random.choice()` for random character selection
* Shuffles the generated characters
* Displays the final generated password

# Technologies Used

* Python 3
* `random` module
* `string` module
* Command Line Interface (CLI)

# How It Works

1. The user enters the required password length.
2. The program creates character sets for uppercase letters, lowercase letters, numbers, and special characters.
3. One random character is selected from each character category.
4. Remaining characters are generated randomly.
5. All characters are shuffled to make the password order unpredictable.
6. The characters are joined together to create the final password.
7. The generated password is displayed on the screen.

# How to Run

Make sure Python is installed on your system.

Run the following command:

```bash
python password_generator.py
```

Then enter the required password length when prompted.

# Sample Output

```text
----- Password Generator -----
Enter password length: 12

Generated Password:
a7@Kp2#Lm9Qx
```

# Project Structure

```text
Password-Generator/
│
├── password_generator.py
└── README.md
```

# Learning Outcomes

Through this project, I learned:

* How to use Python modules
* How to generate random values
* How to work with strings and lists
* How to use loops
* How to take user input
* How to create a simple CLI application
* How to combine different character types to generate passwords

# Author

**Muskan Tamboli**

AI & Data Science Student
AISSMS Institute of Information Technology, Pune
