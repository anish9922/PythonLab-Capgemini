# 3.Sort a list of ticket dictionaries by priority using sorted (..., key=lambda t: t["priority"]). 
tickets = [
    {"id": "INC001", "priority": "P3"},
    {"id": "INC002", "priority": "P1"},
    {"id": "INC003", "priority": "P4"},
    {"id": "INC004", "priority": "P2"}
]

sorted_tickets = sorted(tickets, key=lambda t: t["priority"])

for ticket in sorted_tickets:
    print(ticket)