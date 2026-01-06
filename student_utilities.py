"""
Student utility file...handles all student login and stuff
Made by Xavier Jones on 11/25/25
ChatGPT helped make the load_students function
"""

import csv;

def load_students(studentFile):
    # Load student usernames + passwords
    students = {};
    try:
        with open(studentFile, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file);
            for row in reader:
                username = row["Username"].strip();
                password = row["Password"].strip();
                students[username] = password;
    except FileNotFoundError:
        print(f"Error: '{studentFile}' not found.");
        return {};
    return students;

def student_login(studentFile, max_attempts = 5):
    students = load_students(studentFile);
    attempts = 0;

    while attempts < max_attempts:
        username = input("Enter student username: ").strip();
        password = input("Enter student password: ").strip();

        if username in students and students[username] == password:
            print(f"\nWelcome, {username}!");
            return username;
        else:
            attempts += 1;
            print(f"Incorrect username or password. Attempts left: {max_attempts - attempts}\n");

    print("Too many failed attempts...");
    return None;