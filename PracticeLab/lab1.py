cpuPercentage = int(input("Enter the CPU percentage: "))
diskPercentage = int(input("Enter the Disk percentage: "))
if cpuPercentage < 70 and diskPercentage < 70:
    print("OK")
elif (cpuPercentage > 70 and cpuPercentage < 89) or (diskPercentage > 70 and diskPercentage < 89):
    print("Warning")
else:
    print("Critical")