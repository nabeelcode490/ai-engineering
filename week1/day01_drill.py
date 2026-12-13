


shipments2 = [
    {"id": "S1", "port": "Karachi", "weight_kg": 12000, "hazardous": False},
    {"id": "S2", "port": "Jeddah",  "weight_kg": 18500, "hazardous": True},
    {"id": "S3", "port": "Karachi", "weight_kg": 9000,  "hazardous": False},
    {"id": "S4", "port": "Busan",   "weight_kg": 22000, "hazardous": False},
    {"id": "S5", "port": "Jeddah",  "weight_kg": 7500,  "hazardous": True},
    {"id": "S6", "port": "Karachi", "weight_kg": 15000, "hazardous": True},
]

def count_shipments(shipments) :
    i=0
    for s in shipments :
        i=i+1

    return i

total_shipments = count_shipments(shipments2)

def heaviest(shipments) :
    highest_weight = 0
    highest_weight_shipment_id = ""
    for s in shipments :
        if s["weight_kg"] > highest_weight:
            highest_weight = s["weight_kg"]
            highest_weight_shipment_id = s

    return highest_weight_shipment_id

#this willl find the heaviest weight, but how to keep track of the shipment which had the highest weight? I'm confused, don't tell code, just give some hint. is this right way or some other more better way, tell me about my approach



heavyOne = heaviest(shipments2)
print(f"The highest weight shipment is: {heavyOne}")

def by_port(shipments, port) :
    shipmentsAtThisPort = []
    for s in shipments:
        if s["port"] == port :
            shipmentsAtThisPort.append(s)

    return shipmentsAtThisPort

#does this function makes sense? is it right, how you rate my approach?


shipment_list_for_particular_port = by_port(shipments2, "Jeddah")
print(shipment_list_for_particular_port)

def weight_per_port(shipments) :
    counts = {}
    for s in shipments :
        counts[s["port"]] = counts.get(s["port"], 0) + s["weight_kg"]

    return counts

# i'm confused in this, give hint for this. explain this to me, break it for me, and also explain this graphically to me



print(f"The list that contains the weight per port is this: {weight_per_port(shipments2)}")

def port_names(shipments) : 
    unique_port_names = []
    for s in shipments :
        if s["port"] in unique_port_names:
            continue
        else:
            unique_port_names.append(s["port"])
    return unique_port_names




print(f"Unique ports are: {port_names(shipments2)}")