# Lab 7: Functions 
# 1.	Write classify_priority (impact, urgency) that returns P1 to P4  

def classify_priority(impact, urgency):
    if impact == "high" and urgency == "high":
        return "P1"
    elif (impact == "high" and urgency == "medium") or (impact == "medium" and urgency == "high"):
        return "P2"
    elif (impact == "high" and urgency == "low") or (impact == "low" and urgency == "high") or (impact == "medium" and urgency == "medium"):
        return "P3"
    else:
        return "P4"
    
print(classify_priority("high", "high"))
print(classify_priority("high", "medium"))
print(classify_priority("medium", "medium"))
print(classify_priority("low", "low"))