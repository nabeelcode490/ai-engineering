def cbm(length, width, height) :
    volume = length * width * height
    return volume



result = cbm(2, 1.5, 1)
print(f"Vollume of cube is: {result}")


def is_overweight(weight_kg, limit=20000) :
    if weight_kg<limit : 
        return False
    else :
        return True



overweight_status = is_overweight(19000, 18000)
print(f"Overweight status is: {overweight_status}")


def shipment_label(container, port) :
    return f"'{container}->{port}'"


print(f"Container and destination is: {shipment_label("MSCU1001","Karachi")}")



def total_weight(weights) :
    total=0
    for i in weights :
        total = total + i

    return total

weights = [10000, 12000, 3000, 7900]
print(f"The total weight of containers is: {total_weight(weights)}")

def total_weight2(weights) :
    total=0
    for i in weights :
        total = total + i

    print(f"The sum of all values by inside function is: {total}")

weights2 = [10000, 12000, 3000, 7900, 6790]
print(f"The total weight of containers is: {total_weight2(weights2)}")

