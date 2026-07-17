records = [
    {"name": "A", "minutes": 30},
    {"name": "B", "minutes": 0},
    {"name": "C", "minutes": 45},
]

positive = [record for record in records if record["minutes"] > 0]
total = sum(record["minutes"] for record in positive)
print(len(positive), total)
