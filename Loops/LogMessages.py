logs = [ 
    "INFO: Application Started", 
    "INFO: Database Connected", 
    "ERROR: Database Connection Failed", 
    "WARNING: High Memory Usage", 
    "INFO: Retry Started" 
] 

for log in logs:
    print(log)
    
    if "ERROR" in log:
        print("Critical Error detected")
        break
    print("Log monitoring completed")
