"""
Main Student Module
By: Xavier Jones
Created 11/25/25
"""

from student_utilities import student_login;
from student_menu import student_menu;

student_file = "students.csv";

def main():
    username = student_login(student_file);

    if username is None:
        return  # login failed;

    student_menu(username);

# ChatGPT helped me figure out what to do below
if __name__ == "__main__":
    main();