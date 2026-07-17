def classify(number):
    if number < 0:
        return "negative"
    if number == 0:
        return "zero"
    return "positive"


for value in [-2, 0, 3]:
    print(value, classify(value))
