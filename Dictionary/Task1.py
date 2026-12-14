incidents = [
    {"id": "INC001", "application": "Banking", "priority": "P1", "status": "Open"},
    {"id": "INC002", "application": "Shopping", "priority": "P2", "status": "Closed"},
    {"id": "INC003", "application": "Payment", "priority": "P1", "status": "In Progress"},
    {"id": "INC004", "application": "Banking", "priority": "P3", "status": "Open"},
    {"id": "INC005", "application": "Shopping", "priority": "P1", "status": "Closed"}
]

# 2.	Count open incidents. 
open_count = 0
for incident in incidents:
    if incident["status"] == "Open":
        open_count += 1

print(f"Number of open incidents: {open_count}")

# 3.	Count P1 incidents. 
countP1 = 0
for incident in incidents:
    if incident["priority"] == "P1":
        countP1 +=1
print(f"Number of P1 incidents: {countP1}")