"""
This is the main admin module file for the final project
Made by Xavier Jones
Date Created: 11/18/25
v: 0.3.1
"""

from utilities import admin_login;
from admin_features import admin_menu;

adminFile = "admins.csv";

def main():
    logged_in = admin_login(adminFile); # login
    if not logged_in:
        return;  # exit the program after 5 failed attempts

    admin_menu(); # once the login is successful, launch the admin_menu function

if __name__ == "__main__":
    main();