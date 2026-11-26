import json

filename_json = 'deletesonly.json'
result = set()

with open(filename_json, 'r') as f:
    for line in f:
        data = json.loads(line)
        id_number = data["value"]["idNumber"]
        vessel_id = data["value"]["vesselId"]
        if (id_number, vessel_id) in result:
            print(f"duplikat {id_number} {vessel_id}")
        else:
            result.add((id_number, vessel_id))


for record in result:
    print(f"({record[0]}, '{record[1]}'),")


