shipment = {
    "container":"MSCU1001",
    "port": "Karachi",
    "weight_kg": 12000,
    "containers_count": 23,
    "hazardous": False
}
print(shipment["port"])

print(shipment.get("eta", "not set"))

shipment["weight_kg"] = 14890
shipment["vessel"] = "Maersk"

for key, value in shipment.items():
    print(f"Key is: {key} and value is: {value}")

if "hazardous" in shipment:
    print(shipment["hazardous"])


