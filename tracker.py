"""
Fix it Tix
A command-line help desk ticket tracker.

Author: Bill Kraus (With assistance from Claude AI as a learning coach)
Date: 12/18/2026

This program provides a simple text menu based interface to add, list, close, and filter helpdesk support tickets.
Tickets are saved to tickets.json so they persist between runs.
"""

import datetime

# Defining functions for storing new tickets and displaying tickets that have been added in list form.
tickets = []

def add_ticket():
    description = input("Describe the issue: ")
    timestamp = datetime.date.today()

    while True: # This while loop asks for a priority input and checks against a list of acceptable answers before proceeding

        priority = input("Add a priority level: (low/medium/high)").lower()
        if priority in ["low", "medium", "high"]:
            break
        else:
            print("Please enter a valid priority level: (low/medium/high)")

    ticket = { # Defining the opened ticket contents
        "ID": len(tickets) + 1,
        "Time Stamp": timestamp,
        "Description": description,
        "Priority": priority,
        "Status": "Open",
    }
    tickets.append(ticket)
    print("Ticket Added!", ticket["ID"])

def list_ticket():
    if not tickets:
        print("No tickets in database.")
    for t in tickets: # Defining output structure for opened tickets in list
        print(f"#{t['ID']} {t['Time Stamp']} [{t['Status']}] ({t['Priority']}) {t['Description']}")

# This while loop prompts the user to select a function from a numbered menu

show_menu = True # set initial menu flag

while True:

    if show_menu:
        print("Welcome to: Fix it Tix - Help Desk Ticket Tracker!\n \nPlease make a selection:\n1. Add ticket\n2. List tickets\n3. Help\n4. Quit\n")
    show_menu = True # reset back to default each time

    choice = input("Enter your choice: ")

    if choice == "1":
        add_ticket()
    elif choice == "2":
        list_ticket()
    elif choice == "3": #adding simple help menu to describe user functions
        print("""
    Fix it Tix - Help
    1. Add ticket       - create a new ticket with a description and priority
    2. List tickets     - show all tickets and their status
    3. Help             - show this message
    4. Quit             - exit the program\n""")

        show_menu = False # setting menu flag to false here bypasses the menu for an immediate input request after help menu

    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Please enter a number between 1 and 4")

