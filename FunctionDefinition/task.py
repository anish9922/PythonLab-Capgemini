#  1 Accept Monitoring Metrics
def get_metrics():
    cpu = float(input("Enter CPU Utilization (%): "))
    memory = float(input("Enter Memory Utilization (%): "))
    response = float(input("Enter Response Time (ms): "))
    return cpu, memory, response


#  2 Validate Values
def validate_metrics(cpu, memory, response):
    if cpu < 0 or cpu > 100:
        return False
    elif memory < 0 or memory > 100:
        return False
    elif response < 0:
        return False
    else:
        return True


# 3 Classify Application Status
def check_status(cpu, memory, response):
    if cpu > 90 or memory > 95 or response > 5000:
        return "Critical"

    elif cpu > 75 or memory > 80 or response > 2000:
        return "Warning"

    else:
        return "Healthy"


# 4 Display Report
def display_report(cpu, memory, response, status):
    print("\n----- Application Monitoring Report -----")
    print("CPU Utilization:", cpu, "%")
    print("Memory Utilization:", memory, "%")
    print("Response Time:", response, "ms")
    print("Application Status:", status)


# Main Program
cpu, memory, response = get_metrics()

if validate_metrics(cpu, memory, response):
    status = check_status(cpu, memory, response)
    display_report(cpu, memory, response, status)
else:
    print("Invalid Monitoring Values")