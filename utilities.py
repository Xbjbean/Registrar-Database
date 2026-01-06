"""
This is a utility file for the final project. This handles the login and information
Made by Xavier Jones
Date Created: 11/18/25
v: 0.6.2
"""

import csv; # imports the csv module

def load_admins(adminFile): # should read all admin names and passwords from the csv file
    admins = {};
    try:
        with open(adminFile, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file);
            for row in reader:
                username = row["username"].strip();
                password = row["password"].strip();
                admins[username] = password;
    except FileNotFoundError:
        print(f"Error: '{adminFile}' not found.");
        exit();
    return admins;


def admin_login(adminFile, max_attempts = 5): # max attempts is 5, any more and it stops
    admins = load_admins(adminFile);
    attempts = 0;

    while attempts < max_attempts:
        username = input("Enter admin username: ").strip();
        password = input("Enter admin password: ").strip();

        if username in admins and admins[username] == password:
            print("\nWelcome,", username)
            return True
        else:
            attempts += 1
            print(f"Incorrect username or password. Attempts left: {max_attempts - attempts}\n")

    print("Too many failed attempts. Access denied.")
    return False