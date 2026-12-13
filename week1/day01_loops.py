ports = ["Karachi", "Tokyo", "Mombasa", "Los Angeles", "Wales"]
i = 1
for port in ports:
    print(f"Port {i}: {port}")
    i=i+1

# is there any other better way of keeping counter in python?

for container in range(1,11):
    if container == 7:
        continue
    else:
        print(f"Container no. {container}")


max_weight = 50000
weightPerContainer = 4200
containerLoaded = 0
loadedWeight = 0
while loadedWeight <= max_weight:
    if loadedWeight + 4200 >= 50000:
        break
    loadedWeight = loadedWeight + 4200
    containerLoaded+=1

print(f"Total containers loaded are: {containerLoaded} and weight is {loadedWeight}")

# is it necessary to initialize each variabe before like currently loadedWeight?

weights = [3000, 5000, 25000, 4000, 2000]

for weight in weights:
    if weight>20000:
        print(f"Overweight container found of weight: {weight}")
        break
    


