import json
import csv
from datetime import datetime

filename_json = 'deletesonly.json'
filename_csv = 'database_data.csv'

numbersAndIds = set()
linecounter = 0

def parse_iso_date(date_str):
    if '.' in date_str:
        date, frac = date_str.split('.')
        # Uzupełnij lub obetnij do 6 cyfr (mikrosekund)
        frac = (frac + '000000')[:6]
        date_str = f"{date}.{frac}"
    return datetime.fromisoformat(date_str)

with open(filename_json, 'r') as f:
    for line in f:
        data = json.loads(line)
        linecounter = linecounter + 1
        id_number = data["value"]["idNumber"]
        vessel_id = data["value"]["vesselId"]
        date = data["value"]["creationDate"]

        numbersAndIds.add((id_number, vessel_id, date))
     print("(" + str(id_number) + ", '" + str(vessel_id) +"'), ")


with open(filename_csv, newline='', encoding='utf-8') as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',')
    for cvs_line in csv_reader:
        id_num_csv, vessel_id_csv, date_csv = cvs_line[0], cvs_line[1], cvs_line[2]

        matches = [item for item in numbersAndIds if str(item[0]) == id_num_csv and str(item[1]) == vessel_id_csv]
        for line_from_kafka in matches:
            # Porównujemy pole date
            print(f"Dla : {line_from_kafka[0]} {line_from_kafka[1]}")
            if parse_iso_date(line_from_kafka[2]) < parse_iso_date(date_csv):
                print(f"Data z kafki mniejsza: {line_from_kafka}")
            else:
                print(f"Data z bazy mniejsza: {line_from_kafka} vs {date_csv}")