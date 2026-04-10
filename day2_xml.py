import xml.etree.ElementTree as ET
from lxml import etree

# Parse the tree using xml
tree=ET.parse("data\\facilities.xml")
root = tree.getroot()

for x in root.findall("facility"):
    print(x.find("name").text, x.find("district").text)

# Parse the tree using lxml    
tree2 = etree.parse("data\\facilities.xml")
root2 = tree2.getroot()

hospitals = root2.xpath('.//facility[type="hospital"]')

for hospital in hospitals:
    print(hospital.find("name").text)



