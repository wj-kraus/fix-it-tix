"""
Fix it Tix
A command-line help desk ticket tracker.

Author: Bill Kraus (With assistance from Claude AI as a learning coach)
Date: 12/18/2026

This program provides a simple text menu based interface to add, list, close, and filter helpdesk support tickets.
Tickets are saved to tickets.json so they persist between runs.
"""

import datetime

tickets = []

# function for storing new tickets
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

# function for displaying stored tickets in list form.
def list_ticket():
    if not tickets:
        print("No tickets in database.")
    for t in tickets: # Defining output structure for opened tickets in list
        print(f"#{t['ID']} {t['Time Stamp']} [{t['Status']}] ({t['Priority']}) {t['Description']}")


# function for closing a stored ticket
def close_ticket():
    toClose = input("Enter the ticket ID you would like to close: ")
    for t in tickets:
        if str(t["ID"]) == toClose:
            t["Status"] = "Closed"
            print(f"Ticket #{t['ID']} has been closed.")
            return
        print("Ticket entered not found.")


show_menu = True # set initial menu flag

# This while loop prompts the user to select a function from a numbered menu
while True:

    if show_menu: # initial interface menu
        print("Welcome to: Fix it Tix - Help Desk Ticket Tracker!\n \nPlease make a selection:\n1. Add ticket\n2. List tickets\n3. Help\n4. Quit\n")
    show_menu = True # reset back to default each time

    choice = input("Enter your choice: ")

    if choice == "1":
        add_ticket()
    elif choice == "2":
        list_ticket()
    elif choice == "3": # adding simple help menu to describe user functions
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

