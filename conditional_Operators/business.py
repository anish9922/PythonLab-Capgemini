cpu = int(input("Enter CPU Utilization: "))
Memory = int(input("Enter Memory Utilization: "))
responseTime = int(input("Enter Application Time: "))

if cpu > 90 or Memory > 95 or responseTime > 5000:
    print("Status : Critical")
elif cpu > 75 or Memory > 80 or responseTime > 2000 :
    print("Status : Warning")
else:
    print("Status : Healthy")