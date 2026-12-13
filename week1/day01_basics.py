containerId= "MSC20298977"
weight_kg = 34440.5
num_boxes = 144
is_hazardous = False

print (type(weight_kg))

print(f"weight of {containerId} is {weight_kg} and it's type is {type(containerId)}")

if weight_kg>20000:
    print("Overweight")
elif weight_kg>15000:
    print("Heavy")
else:
    print("Normal")


port = "Tokyo"
containers= 45
weight_inkg= 78330.3
is_dangerous= False

print(f"Type of port: {type(port)}, Type of container: {type(containers)}, Type of weight_kg: {type(weight_inkg)}, Type of is_dangerous: {type(is_dangerous)}")
print(f"The no.of containers is {containers} that are leaving {port} and weight is {weight_inkg}")

weight_perContainer= round(weight_inkg/containers, 1)
print(f"Weight per container is: {weight_perContainer}")

if is_dangerous==True and weight_perContainer>15000:
    print("Needs special approval")
elif weight_perContainer>20000:
    print("Heavy Load")
else:
    print("OK to ship")


ports = ["Karachi", "Tokyo", "Yokohama"]

for port in ports:
    print(f"these are the ports {port}")


for i in range(5):
    print(i)

for i in range(1, 5):
    print(i)


load = 0
while load < 20000:
    load = load + 5500
    print(f"The load is now: {load}")

print("Testing the continue and break")
for i in range(1, 9):
    if i==4:
        continue
    elif i==8:
        break
    print(i)
