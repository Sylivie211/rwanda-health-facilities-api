# day1_json.py
# Builds the initial facilities dataset and saves it to data/facilities.json

import json

facilities = [
    {
        "id": 1,
        "name": "Kigali University Teaching Hospital",
        "type": "hospital",
        "district": "Gasabo",
        "coordinates": {"latitude": -1.9536, "longitude": 30.0605},
        "services": ["emergency", "surgery", "maternity", "pediatrics"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 2,
        "name": "Kibagabaga District Hospital",
        "type": "hospital",
        "district": "Gasabo",
        "coordinates": {"latitude": -1.9278, "longitude": 30.1045},
        "services": ["emergency", "maternity", "general"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 3,
        "name": "Remera Health Center",
        "type": "health_center",
        "district": "Gasabo",
        "coordinates": {"latitude": -1.9502, "longitude": 30.1123},
        "services": ["consultation", "vaccination", "maternity"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 4,
        "name": "Kicukiro Health Center",
        "type": "health_center",
        "district": "Kicukiro",
        "coordinates": {"latitude": -1.9823, "longitude": 30.0721},
        "services": ["consultation", "vaccination", "family planning"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 5,
        "name": "Nyamirambo Clinic",
        "type": "clinic",
        "district": "Nyarugenge",
        "coordinates": {"latitude": -1.9901, "longitude": 30.0412},
        "services": ["consultation", "pharmacy"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 6,
        "name": "Muhima District Hospital",
        "type": "hospital",
        "district": "Nyarugenge",
        "coordinates": {"latitude": -1.9567, "longitude": 30.0489},
        "services": ["emergency", "surgery", "general"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 7,
        "name": "Masaka Hospital",
        "type": "hospital",
        "district": "Kicukiro",
        "coordinates": {"latitude": -2.0123, "longitude": 30.0891},
        "services": ["emergency", "maternity", "pediatrics"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 8,
        "name": "Kanombe Health Center",
        "type": "health_center",
        "district": "Kicukiro",
        "coordinates": {"latitude": -1.9734, "longitude": 30.1398},
        "services": ["consultation", "vaccination", "family planning"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 9,
        "name": "Kimironko Health Center",
        "type": "health_center",
        "district": "Gasabo",
        "coordinates": {"latitude": -1.9401, "longitude": 30.1187},
        "services": ["consultation", "maternity", "vaccination"],
        "last_updated": "2026-04-06"
    },
    {
        "id": 10,
        "name": "Gikondo Clinic",
        "type": "clinic",
        "district": "Kicukiro",
        "coordinates": {"latitude": -1.9789, "longitude": 30.0654},
        "services": ["consultation", "pharmacy"],
        "last_updated": "2026-04-06"
    }
]

# print formatted JSON to inspect it before saving
facilityObj = json.dumps(facilities, indent=2)
print(facilityObj)
print(type(facilityObj))

import os
os.makedirs("data", exist_ok=True)
# save to file
with open("data/facilities.json", "w") as f:
    json.dump(facilities, f, indent=2)

# read back and print all facility names to confirm it worked
data = json.loads(facilityObj)
for facility in facilities:
    print(facility["name"])

