cpu_uses = int(input("Enter the CPU usage Utilization percentage: "))

if cpu_uses > 80:
    print("Alert!")
elif cpu_uses >= 50 and cpu_uses <=80:
    print("Need to monitor")
else:
    print("application is working a per expectation")
    
    