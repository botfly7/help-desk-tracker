import json
import os

TICKET_FILE = "tickets.json"

class Ticket:
    def __init__(self, ticket_id, title, description, priority, status):
        self.ticket_id = ticket_id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        

    def __str__(self): 
        return f"Ticket ID: {self.ticket_id}\nTitle: {self.title}\nDescription: {self.description}\nPriority: {self.priority}\nStatus: {self.status}"

def find_ticket(tickets, ticket_id):
    for ticket in tickets:
        if str(ticket.ticket_id) == ticket_id:
            return ticket
    return None

tickets = []
next_ticket_id = 1
choice = ""

def save_tickets(tickets, next_ticket_id):
    data = {
        "next_ticket_id": next_ticket_id,
        "tickets": [ticket.__dict__ for ticket in tickets]
    }

    temp_file = TICKET_FILE + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
        file.flush()
        os.fsync(file.fileno())

    os.replace(temp_file, TICKET_FILE)


def load_tickets():
    try:
        with open(TICKET_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return [], 1

    tickets = [Ticket(**ticket_data) for ticket_data in data["tickets"]]
    return tickets, data["next_ticket_id"]

tickets, next_ticket_id = load_tickets()

while choice != "7":
    print("\nHelp Desk Ticket Tracker")
    print("1. Create a new ticket")
    print("2. View all tickets")
    print("3. Update ticket status")
    print("4. Delete ticket")
    print("5. Update ticket details")
    print("6. Search tickets")
    print("7. Exit")
    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("\nInvalid choice. Please try again.")
        continue

    if choice == "1":
        ticket_id = next_ticket_id
        next_ticket_id += 1

        title = input("Enter ticket title: ")
        description = input("Enter ticket description: ")
        priority = input("Enter ticket priority (Low, Medium, High): ")
        status = "Open"

        new_ticket = Ticket(ticket_id, title, description, priority, status)
        tickets.append(new_ticket)

        print("\nNew ticket created:")
        print(new_ticket)
        save_tickets(tickets, next_ticket_id)

    if choice == "2":
        if len(tickets) == 0:
            print("\nNo tickets available.")
        else:
            for ticket in tickets:
                print("\nTicket Details:")
                print(ticket)

    if choice == "3":
        ticket_id = input("Enter the ticket ID to update status: ")
        found_ticket = find_ticket(tickets, ticket_id)

        if found_ticket:
            new_status = input("Enter new status (Open, In Progress, Closed): ")
            found_ticket.status = new_status
            print("\nTicket status updated:")
            print(found_ticket)
            save_tickets(tickets, next_ticket_id)
        else:
            print("\nTicket not found.")

    if choice == "4":
        ticket_id = input("Enter the ticket ID to delete: ")
        found_ticket = find_ticket(tickets, ticket_id)

        if found_ticket:
            tickets.remove(found_ticket)
            print("\nTicket deleted.")
            save_tickets(tickets, next_ticket_id)
        else:
            print("\nTicket not found.")

    if choice == "5":
        ticket_id = input("Enter the ticket ID to update details: ")
        found_ticket = find_ticket(tickets, ticket_id)

        if found_ticket:
            new_title = input("Enter new title (leave blank to keep current): ")
            new_description = input("Enter new description (leave blank to keep current): ")
            new_priority = input("Enter new priority (Low, Medium, High) (leave blank to keep current): ")

            if new_title:
                found_ticket.title = new_title
            if new_description:
                found_ticket.description = new_description
            if new_priority:
                found_ticket.priority = new_priority

            print("\nTicket details updated:")
            print(found_ticket)
            save_tickets(tickets, next_ticket_id)
        else:
            print("\nTicket not found.")
    
    if choice == "6":
        ticket_id = input("Enter the ticket ID to search: ")
        found_ticket = find_ticket(tickets, ticket_id)

        if found_ticket:
            print("\nTicket Found:")
            print(found_ticket)
        else:
            print("\nTicket not found")

    if choice == "7":
        print("\nExiting the Help Desk Ticket Tracker. Goodbye!")

#test