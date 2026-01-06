"""
Admin features module:
This handles adding students and courses, and viewing them. This is a utility file.
Made by Xavier Jones on November 20th, 2025
v: 0.8.1
Chat GPT helped to create the initial setup section and checks section.
"""

# imports
import csv;
import os;
import sys;

# variables
student_file = "students.csv";
course_file = "courses.csv";
enrollments_file = "enrollments.csv";

# Response arrays
add_student_responses = ['1', 'add student', 'new student', 'add a new student', 'add new student'];
add_course_responses = ['2', 'add course', 'new course', 'add a new course', 'add new course'];
view_student_responses = ['3', 'view students', 'view all students', 'view student'];
view_course_responses = ['4', 'view courses', 'view all courses', 'view course'];
view_enrolled_courses_responses = ['5', 'enrolled', 'view enrolled', 'view enrolled courses', 'enrollment', 'view student courses', 'view student enrolled courses', 'view student-enrolled courses'];
exit_responses = ['6', 'leave', 'esc', 'exit', 'terminate', 'stop'];


# ---------------- INITIAL SETUP ---------------- #
def initialize_files(): # Create CSVs with headers
    if not os.path.exists(student_file):
        with open(student_file, "w", newline="") as f:
            writer = csv.writer(f);
            writer.writerow(["First Name", "Last Name", "Username", "Password", "Email"]);

    if not os.path.exists(course_file):
        with open(course_file, "w", newline="") as f:
            writer = csv.writer(f);
            writer.writerow(["Course Number", "Course Title"]);


# checks
def username_exists(username):
    """Check if student username already exists."""
    with open(student_file, "r") as f:
        reader = csv.DictReader(f);
        return any(row["Username"].lower() == username.lower() for row in reader);


def course_exists(course_num):
    """Check if course number already exists."""
    with open(course_file, "r") as f:
        reader = csv.DictReader(f);
        return any(row["Course Number"].lower() == course_num.lower() for row in reader);


# --- add a student ---

def add_student():
    print("\n=== ADD NEW STUDENT ===");

    while True:
        first = input("First name: ");
        last = input("Last name: ");
        username = input("Username: ");

        while username_exists(username):
            print("Username already exists.");
            username = input("Enter a different username: ");

        password = input("Password: ");
        email = input("Email: ");

        # Save to CSV
        with open(student_file, "a", newline="") as f:
            writer = csv.writer(f);
            writer.writerow([first, last, username, password, email]);

        print("Student added successfully!");

        if input("Add another student? (y/n): ").lower().strip() != 'y':
            break;


# --- add a course ---

def add_course():
    print("\n=== ADD NEW COURSE ===");

    while True:
        cnum = input("Course Number: ");

        while course_exists(cnum):
            print("Course number already exists.");
            cnum = input("Enter a different course number: ");

        title = input("Course Title: ");

        with open(course_file, "a", newline="") as f:
            writer = csv.writer(f);
            writer.writerow([cnum, title]);

        print("Course added successfully!");

        if input("Add another course? (y/n): ").lower().strip() != 'y':
            break;


# --- view students and courses AND VIEW INDIVIDUAL'S COURSES---
def view_students():
    print("\n===== STUDENT INFORMATION =====")
    with open(student_file, "r") as f:
        reader = csv.reader(f);
        for row in reader:
            print(" | ".join(row));
    print();


def view_courses():
    print("\n===== COURSE INFORMATION =====")
    with open(course_file, "r") as f:
        reader = csv.reader(f);
        for row in reader:
            print(" | ".join(row));
    print();

def view_enrolled_courses(): # Allows admins to view each individual student's enrolled courses
    print("\n===== STUDENT-ENROLLED COURSES =====");
    with open(enrollments_file, "r") as f:
        reader = csv.reader(f);
        for row in reader:
            print(" | ".join(row));
    print();

# --- admin menu --- should pop up after every command is done...such as: adding a student
def admin_menu():
    initialize_files();

    while True:
        print("\n=========== ADMIN MENU ===========");
        print("1. Add a new student");
        print("2. Add a new course");
        print("3. View all students");
        print("4. View all courses");
        print("5. View student-enrolled courses");
        print("6. Exit admin menu");

        choice = input("Choose an option: ").lower(); # makes answer lowercase

        if choice in add_student_responses:
            add_student();
        elif choice in add_course_responses:
            add_course();
        elif choice in view_student_responses:
            view_students();
        elif choice in view_course_responses:
            view_courses();
        elif choice in view_enrolled_courses_responses:
            view_enrolled_courses();
        elif choice in exit_responses:
            print("Exiting program...");
            sys.exit();
            break;
        else:
            print("Invalid choice. Try again.");