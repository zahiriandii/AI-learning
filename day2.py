departures = [
    {"line": "U1", "destination": "Fürth Hardhöhe", "minutes": 7},
    {"line": "U2", "destination": "Flughafen", "minutes": 7},
    {"line": "U1", "destination": "Langwasser Süd", "minutes": 2},
    {"line": "U3", "destination": "Gustav-Adolf-Straße", "minutes": 11},
    {"line": "U2", "destination": "Röthenbach", "minutes": 3},
]

# # map:  stream().map(d -> d.get("line")).toList()
lines = [d["line"] for d in departures]

# filter + map:  stream().filter(...).map(...).toList()
departures_in_5_minutes = [d["destination"] for d in departures if d["minutes"] <= 5]

# set (removes duplicates):  Collectors.toSet()
unique_lines = {d["line"] for d in departures}

# dict:  Collectors.toMap(...)
by_destination = {d["destination"]: d["minutes"] for d in departures}

total = sum(d["minutes"] for d in departures)
any_late = any(d["minutes"] > 7 for d in departures)

print(f"Lines: {lines}")
print(f"Departures in 5 minutes: {departures_in_5_minutes}")
print(f"Unique lines: {unique_lines}")
print(f"By destination: {by_destination}")
print(f"Total minutes: {total}")
print(f"Any late departures: {any_late}")


def format_departure(d: dict, show_minutes: bool = True) -> str:
    """Return a human readable departure line, e.g. 'U1 to Fürth Hardhöhe in 4 minutes'."""
    if show_minutes:
        return f"{d['line']} -> {d['destination']} in {d['minutes']} minutes"
    else:
        return f"{d['line']} -> {d['destination']}"


print("\nFormatted departures:", format_departure(departures[0], show_minutes=False))


for key, value in departures[0].items():
    print(key, value)

for d in departures:
    for key, value in d.items():
        print(key, value)
    print("----")
