"""
Student menu module
Made by Xavier Jones on 11/25/25
"""
import sys;

# Responses
enroll_responses = ['1', 'enroll', 'enroll in course', 'enroll in a course'];
view_responses = ['2', 'view', 'view my enrollments', 'view enrollments', 'view course', 'view courses'];
exit_responses = ['3', 'exit', 'logout', 'done', 'leave', 'quit'];

from student_features import enroll_in_course, view_my_enrollments;
from student_utilities import student_login;

student_file = "students.csv";


def student_menu(username):
    while True:
        print("\n======= STUDENT MENU =======");
        print("1. Enroll in a course");
        print("2. View my enrollments");
        print("3. Exit");

        choice = input("Choose an option: ").strip().lower();

        if choice in enroll_responses:
            enroll_in_course(username);
        elif choice in view_responses:
            view_my_enrollments(username);
        elif choice in exit_responses:
            print("Exiting program...\n");
            sys.exit();
            break;
        else:
            print("Invalid choice. Try again.\n");