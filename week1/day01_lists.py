ports = ["Karachi", "Tokyo", "Dubai", "Rotterdam", "Busan"]

print(ports[0])
print(ports[-1])

print(ports[-3:-1])

ports.append("Jeddah")
print(ports[5])
ports.remove("Dubai")
print(ports[2])

ports[2]="Multan"

print(ports[2])

print("Multan" in ports)


#exercises

containers = ["MSCU1001", "MAEU2002", "CMAU3003", "HLXU4004", "MSCU5005"]
weights = [12000, 18500, 9000, 22000, 15000]

print(containers[0])
print(containers[-1])
print(len(containers))

print(containers[0:3])

containers.append("OOLU6006")
weights.append(7000)


containers.remove("CMAU3003")

print(sum(weights))
print(max(weights))
print(min(weights))

light_loads = []
for w in weights:
    if w < 15000:
        light_loads.append(w)

for i in light_loads:
    print(i)

container_id = input("Container id: ")
if container_id in containers:
    print("Found")

# is this true or we have to run the loop?
print(containers)