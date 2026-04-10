import xml.etree.ElementTree as ET
import json

#A function to read data from facilities.xml
def xml_to_json(filepath):
    tree=ET.parse(filepath)
    root = tree.getroot()

    facilities = []
    for fac in root.findall("facility"):
        facilities_dic = {
                            "id": int(fac.get("id")),
                            "name": fac.find("name").text,
                            "type": fac.find("type").text,
                            "district": fac.find("district").text,
                            "coordinates": {
                            "latitude": float(fac.find("coordinates/latitude").text),
                            "longitude": float(fac.find("coordinates/longitude").text)
                            },
                            "services": [s.text for s in fac.findall("services/service")],
                            "last_updated": fac.find("last_updated").text
                         }
        facilities.append(facilities_dic)


    return facilities

if __name__ == "__main__":
    result = xml_to_json("data\\facilities.xml")

    for r in result:
        print(r["name"])

    # Write data to facilities.json

    with open ("data\\facilities.json", "w") as f:
        json.dump(result, f, indent=4)



    
