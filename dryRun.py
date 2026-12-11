count = 0
 
for i in range(1, 4):
 
    for j in range(1, 4):
 
        if i == j:
            continue
 
        count += 1
 
print(count)