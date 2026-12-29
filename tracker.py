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

#-------------------------Functions-------------------------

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

# adding a function menu after a task output
def working_menu():
    print("""
    What would you like to do:\n  
    1. Add ticket       
    2. List tickets     
    3. Filter tickets     
    4. Close a ticket    
    5. Reopen ticket             
    6. Help
    7. Quit\n""")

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
    working_menu()

# function for displaying stored tickets in list form.
def list_ticket():
    print(f"{divider}\n\nCurrent Tickets: \n")
    if not tickets:
        print("No tickets in database.")
    for t in tickets: # Defining output structure for opened tickets in list
        print(f"#{t['ID']} {t['Time Stamp']} [{t['Status']}] ({t['Priority']}) {t['Description']}")
    working_menu()

# function to filter tickets by priority, keyword, or status
def filter_tickets():
    filterMap = {
        "p": "priority",
        "k": "keyword",
        "s": "status",
        "priority": "priority",
        "keyword": "keyword",
        "status": "status",
    }
    priorityMap = {
        "l": "low",
        "m": "medium",
        "h": "high",
        "low": "low",
        "medium": "medium",
        "high": "high",
    }
    statusMap = {
        "o": "open",
        "c": "closed",
        "open": "open",
        "closed": "closed",
    }
    while True:
        filterInput = input("Please select a filter to continue (Priority/Keyword/Status): ").lower()
        if filterInput in filterMap:
            filterChoice = filterMap[filterInput]
            break
        else:
            print("Invalid filter.")

    if filterChoice == "priority":
        while True:
            wanted = input("Select a priority level (low/medium/high): ").lower()
            if wanted in priorityMap:
                wanted = priorityMap[wanted]
                break
            else:
                print("Invalid priority level.")
        matches = [t for t in tickets if t["Priority"] == wanted]
    elif filterChoice == "keyword":
        while True:
            wanted = input('Select a keyword in "Description": ').lower()
            if wanted in {"Description"}:
                break
            else:
                print("Keyword not found.")
        matches = [t for t in tickets if wanted in t["Description"].lower()]
    elif filterChoice == "status":
        while True:
            wanted = input("Select a status level (open/closed): ").lower()
            if wanted in statusMap:
                wanted = statusMap[wanted]
                break
            else:
                print("Invalid status level.")
        matches = [t for t in tickets if t["Status"].lower() == wanted]

    print(f'\n{divider}\n\nCurrent Tickets matching: {filterChoice} "{wanted}"\n')

    if not matches:
        print("No matching tickets found.")
    for t in matches:
        print(f"#{t['ID']} {t['Time Stamp']} [{t['Status']}] ({t['Priority']}) {t['Description']}")
    working_menu()

#----> Goals: add input map to create input shortcuts

# function for closing a stored ticket
def close_ticket():
    toClose = input("Enter the ticket ID you would like to close: ")
    for t in tickets:
        if str(t["ID"]) == toClose and t["Status"] == "Open":
            t["Status"] = "Closed"
            print(f"Ticket: #{t['ID']} has been closed.")
            save_tickets()
            working_menu()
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
            working_menu()
            return
    print("Ticket not found.")

#--------------------Main Program Loop--------------------

# This while loop prompts the user to select a function from a numbered menu
show_menu = True # set initial menu flag
while True:

    if show_menu: # initial interface menu
        print(f"\n\n{'=' * 100}\n\n{' ' * 25}Welcome to: Fix it Tix - Help Desk Ticket Tracker!\n\n{'=' * 100}\n\nPlease make a selection:\n\n1. Add ticket\n2. List tickets\n3. Filter Tickets\n4. Close a ticket\n5. Reopen a Ticket\n6. Help Menu\n7. Quit\n")
    show_menu = True # reset back to default each time

    choice = input(f"Enter your choice: ")
    print(" ")

    if choice == "1":
        add_ticket()
        show_menu = False # flag bypasses the menu for an immediate input request
    elif choice == "2":
        list_ticket()
        show_menu = False
    elif choice == "3":
        filter_tickets()
        show_menu = False
    elif choice == "4":
        close_ticket()
        show_menu = False
    elif choice == "5":
        reopen_ticket()
        show_menu = False
    elif choice == "6": # adding simple help menu to describe user functions
        print("""
    Fix it Tix - Help
    1. Add ticket       - create a new ticket with a description and priority
    2. List tickets     - show all tickets and their status
    3. Filter tickets   - Filter tickets by priority, keyword or status
    4. Close ticket     - Close a ticket
    5. Reopen ticket    - reopen a closed ticket
    6. Help             - show this message
    7. Quit             - exit the program\n""")
        show_menu = False

    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Please enter a number between 1 and 7")
        show_menu = False

#-----> Extended Goals: condense input options into single optioned inputs ex. open/close merged into single "Update status" function












































