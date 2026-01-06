"""
Student features file
Made by: Xavier Jones on 11/25/25
Version 0.8
"""

import csv;
import os;

course_file = "courses.csv";
enrollment_file = "enrollments.csv";

# Make sure file exists;
def initialize_enrollment_file():
    if not os.path.exists(enrollment_file):
        with open(enrollment_file, "w", newline="") as f:
            writer = csv.writer(f);
            writer.writerow(["Username", "Course Number", "Course Title"]);


def load_courses(): # returns list of all courses
    courses = [];
    with open(course_file, "r") as f:
        reader = csv.DictReader(f);
        for row in reader:
            courses.append(row);
    return courses;


def student_already_enrolled(username, course_num): # checks if already enrolled
    if not os.path.exists(enrollment_file):
        return False;

    with open(enrollment_file, "r") as f:
        reader = csv.DictReader(f);
        for row in reader:
            if row["Username"] == username and row["Course Number"] == course_num:
                return True;
    return False;

# ChatGPT helped to make the function below
def enroll_in_course(username):
    initialize_enrollment_file();
    courses = load_courses();

    if not courses:
        print("No courses available.\n");
        return;

    print("\n===== AVAILABLE COURSES =====");
    for i, c in enumerate(courses, start=1):
        print(f"{i}. {c['Course Number']} - {c['Course Title']}");

    choice = input("Select a course by number: ");

    if not choice.isdigit() or int(choice) not in range(1, len(courses) + 1):
        print("Invalid selection.\n");
        return;

    chosen = courses[int(choice) - 1];
    cnum = chosen["Course Number"];
    ctitle = chosen["Course Title"];

    # Check duplicate enrollment
    if student_already_enrolled(username, cnum):
        print("\nYou are already enrolled in this course.\n");
        return;

    # Write enrollment to CSV file
    with open(enrollment_file, "a", newline="") as f:
        writer = csv.writer(f);
        writer.writerow([username, cnum, ctitle]);

    print(f"\nSuccessfully enrolled in: {cnum} - {ctitle}\n");


def view_my_enrollments(username): # view all enrollments for specific student
    print("\n===== YOUR ENROLLMENTS =====");

    exists = False;

    if not os.path.exists(enrollment_file):
        print("No enrollment records found.\n");
        return;

    with open(enrollment_file, "r") as f:
        reader = csv.DictReader(f);
        for row in reader:
            if row["Username"] == username:
                print(f"{row['Course Number']} - {row['Course Title']}");
                exists = True;

    if not exists:
        print("You are not enrolled in any courses yet.\n");
    else:
        print();