import csv

def check_status(value, threshold):
    if value == "" or value is None:
        return "MISSING"
    try:
        v = float(value)
        t = float(threshold)
    except:
        return "INVALID"
    if v < 0 or v > 100:
        return "INVALID"
    if v > t:
        return "ALERT"
    else:
        return "NORMAL"

with open('practice-data.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        result = check_status(row['value'], row['threshold'])
        print(row['sample_id'], "|", row['sensor'], "|", row['value'], "/", row['threshold'], "->", result)