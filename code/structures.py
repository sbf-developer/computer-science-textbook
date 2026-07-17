scores = {"Ada": [10, 12, 11], "Grace": [9, 10, 12]}

for name in sorted(scores):
    values = scores[name]
    average = sum(values) / len(values)
    print(name, round(average, 2))
