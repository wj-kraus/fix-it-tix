"""
Fix it Tix
A command-line help desk ticket tracker.

Author: Bill Kraus (With assistance from Claude AI as a learning coach)
Date: 12/18/2026

This program provides a simple text menu based interface to add, list, close, and filter helpdesk support tickets.
Tickets are saved to tickets.json so they persist between runs.
"""

import datetime
import json

divider = "=" * 100

# functions to save tickets to JSON file and load into/out of program
def load_tickets():
    try:
        with open("tickets.json") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tickets():
    with open("tickets.json", "w") as f:
        json.dump(tickets, f, indent=2)

tickets = load_tickets()

# function for storing new tickets
def add_ticket():
    description = input("Please describe the issue: ")
    timestamp = str(datetime.date.today())
    priorityMap = {
        "l": "low",
        "m": "medium",
        "h": "high",
        "low": "low",
        "medium": "medium",
        "high": "high",
    }
    while True: # This while loop asks for a priority input and checks against a list of acceptable answers before proceeding
        priorityInput = input("Add a priority level: (low/medium/high)").lower()
        if priorityInput in priorityMap:
            priority = priorityMap[priorityInput]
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
    save_tickets()
    print("Ticket Added!", ticket["ID"])

# function for displaying stored tickets in list form.
def list_ticket():
    print(f"{divider}\n\nCurrent Tickets: \n")
    if not tickets:
        print("No tickets in database.")
    for t in tickets: # Defining output structure for opened tickets in list
        print(f"#{t['ID']} {t['Time Stamp']} [{t['Status']}] ({t['Priority']}) {t['Description']}")
    # adding a function menu after the list output
    print("""
    What would you like to do:\n  
    1. Add ticket       - create a new ticket with a description and priority
    2. List tickets     - show all tickets and their status
    3. Close ticket     - close a ticket
    4. Reopen ticket    - reopen a closed ticket
    5. Help             - show this message
    6. Quit             - exit the program\n""")

# function for closing a stored ticket
def close_ticket():
    toClose = input("Enter the ticket ID you would like to close: ")
    for t in tickets:
        if str(t["ID"]) == toClose and t["Status"] == "Open":
            t["Status"] = "Closed"
            print(f"Ticket: #{t['ID']} has been closed.")
            save_tickets()
            return
        elif str(t["ID"]) == toClose and t["Status"] == "Closed":
            print(f"Ticket: #{t['ID']} is already closed.")
            return
    print("Ticket not found.")

# function for reopening a closed ticket
def reopen_ticket():
    reOpen = input("Enter the ticket ID you would like to reopen: ")
    for t in tickets:
        if str(t["ID"]) == reOpen and t["Status"] == "Open":
            print(f"Ticket: #{t['ID']} is already open.")
            return
        elif str(t["ID"]) == reOpen and t["Status"] == "Closed":
            t["Status"] = "Open"
            print(f"Ticket: #{t['ID']} has been reopened.")
            save_tickets()
            return
    print("Ticket not found.")

# This while loop prompts the user to select a function from a numbered menu
show_menu = True # set initial menu flag
while True:

    if show_menu: # initial interface menu
        print(f"{'=' * 100}\n\n{' ' * 25}Welcome to: Fix it Tix - Help Desk Ticket Tracker!\n\n{'=' * 100}\nPlease make a selection:\n\n1. Add ticket\n2. List tickets\n3. Close a Ticket\n4. Reopen a ticket\n5. Help\n6. Quit\n")
    show_menu = True # reset back to default each time

    choice = input(f"Enter your choice: ")

    if choice == "1":
        add_ticket()
    elif choice == "2":
        list_ticket()
        show_menu = False # flag bypasses the menu for an immediate input request after list output)
    elif choice == "3":
        close_ticket()
    elif choice == "4":
        reopen_ticket()
    elif choice == "5": # adding simple help menu to describe user functions
        print("""
    Fix it Tix - Help
    1. Add ticket       - create a new ticket with a description and priority
    2. List tickets     - show all tickets and their status
    3. Close ticket     - close a ticket
    4. Reopen ticket    - reopen a closed ticket
    5. Help             - show this message
    6. Quit             - exit the program\n""")
        show_menu = False # setting menu flag to false here bypasses the menu for an immediate input request after help menu

    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Please enter a number between 1 and 6")
