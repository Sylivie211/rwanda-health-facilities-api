 #you need a function that opens a text file and returns a list of names. Think about:

#What mode do you open a file in just to read it?
with open("facility_names.txt", "r") as r:
    name_list = []
    facility_name =r.read()
    name_list.append(facility_name)
    print(name_list)
    
  
print("after adding") 

# Write a function that appends a new facility name to that file.
def addFacility(new_facility):
    name_list.append(new_facility)
    print(name_list)

addFacility("Rwamagana Provincial Hospital")
#Which method reads all lines and returns them as a list?
