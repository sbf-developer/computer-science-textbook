import math


def softmax(values):
    largest = max(values)
    numerators = [math.exp(value - largest) for value in values]
    total = sum(numerators)
    return [value / total for value in numerators]


scores = [2.0, 1.0, 0.0]
weights = softmax(scores)
print([round(weight, 3) for weight in weights])
