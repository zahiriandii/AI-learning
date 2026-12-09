departures = [
    {"line": "U1", "Destination ": "Fürth HardHöhe", "minutes": 3},
    {"line": "U2", "Destination ": "Flughafen", "minutes": 5},
    {"line": "U3", "Destination ": "Maxfeld", "minutes": 7},
    {"line": "U1", "Destination ": "Bärenschanze", "minutes": 10},
    {"line": "U3", "Destination ": "Röthenbach", "minutes": 12},
]

for departure in departures:
    if departure["minutes"] <= 5:
        print(
            f"Line: {departure['line']}, Destination: {departure['Destination ']}, Minutes: {departure['minutes']}"
        )


counts = {}
for departure in departures:
    line = departure["line"]
    counts[line] = counts.get(line, 0) + 1

print(f"Departures count by line: {counts}")
