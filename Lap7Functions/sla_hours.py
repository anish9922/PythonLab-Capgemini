# 2.	Write sla_hours (priority, kind="resolution") with a default argument. 
def sla_hours(priority, kind="resolution"):
    if kind == "resolution":
        if priority == "P1":
            return 4
        elif priority == "P2":
            return 8
        elif priority == "P3":
            return 24
        elif priority == "P4":
            return 48
    
          
print(sla_hours("P1"))
print(sla_hours("P2"))
print(sla_hours("P3"))
print(sla_hours("P4"))