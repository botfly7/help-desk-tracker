# Help Desk Ticket Tracker

A command-line ticket tracker written in Python. It mimics how an IT help desk logs and follows support requests: create a ticket, update its status, edit it, and close it out. Tickets are saved to a file, so they are still there the next time you run the program.

## Features

- Create tickets with a title, description, and priority (Low, Medium, High)
- View all tickets
- Update a ticket's status (Open, In Progress, Closed)
- Edit a ticket's title, description, or priority (leave a field blank to keep its current value)
- Delete tickets
- Ticket IDs are generated automatically, and an ID is never reused, even after a ticket is deleted
- Tickets are saved to `tickets.json` after every change and loaded again when the program starts

## Requirements

- Python 3.6 or newer
- No external libraries (it only uses the built-in `json` and `os` modules)

## How to run

```
python tracker.py
```

On some systems the command is `python3` instead of `python`.

Your tickets are stored in `tickets.json` in the folder you run the program from. The file is created the first time you add a ticket.

## Example

Main menu:

```
Help Desk Ticket Tracker
1. Create a new ticket
2. View all tickets
3. Update ticket status
4. Delete ticket
5. Update ticket details
6. Exit
Enter your choice:
```

A ticket:

```
Ticket ID: 1
Title: Wi-Fi Issue
Description: Cannot connect to campus Wi-Fi
Priority: High
Status: Open
```

## How it works

- The `Ticket` class holds the data for one ticket and knows how to print itself.
- `find_ticket()` looks up a ticket by its ID. The update, delete, and edit options all use it.
- `save_tickets()` and `load_tickets()` read and write the JSON file. Saving writes to a temporary file first and then swaps it in, so a crash in the middle of a save can't leave a half-written file.
- The next ticket ID is saved along with the tickets, so IDs stay unique after a restart.

## What I learned

- Turning repeated code into a function (`find_ticket`) so a fix only has to be made in one place
- `input()` always returns text, so comparing it to a numeric ID needs a conversion
- Saving the ID counter along with the tickets so IDs stay unique across restarts
- Reading and writing JSON, and handling a missing file on the first run

## Ideas for later

- Only accept valid priority and status values
- Handle a damaged `tickets.json` without crashing
- Filter tickets by status and sort them by priority
- Show a total ticket count
