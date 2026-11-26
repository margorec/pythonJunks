import json

filename = 'data.json'

# with open(filename, 'r') as f:
#     for line in f:
#         data = json.loads(line)
#         states.add(data["value"]["lcValidStateR"])
#         if (data["value"]["lcValidStateR"] == None):
#             print(line)
#
#
# print(states)

vesselIdsAndNamesSet = set()
counter = 0
linecounter = 0

with open(filename, 'r') as f:
    for line in f:
        data = json.loads(line)
        linecounter = linecounter +1
        vesselMaintenance = data["value"]
        if (vesselMaintenance["lcValidStateR"] != "D" and (vesselMaintenance["vesselId"], vesselMaintenance["idNumber"]) in vesselIdsAndNamesSet):
            print("Uuuu, zjebanko" + str(vesselMaintenance["vesselId"]) + ":" + vesselMaintenance["idNumber"])
        if (vesselMaintenance["lcValidStateR"] == "D"):
            vesselIdsAndNamesSet.add((vesselMaintenance["vesselId"], vesselMaintenance["idNumber"]))
            counter = counter + 1

for entry in vesselIdsAndNamesSet:
    print(entry[0])

print("tyle było deletów:" + str(counter))
print("Line count:" + str(linecounter))


