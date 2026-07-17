def predict(weight, bias, x):
    return weight * x + bias


weight = 0.0
bias = 0.0
data = [(0.0, 1.0), (1.0, 3.0), (2.0, 5.0)]
learning_rate = 0.05

for _ in range(2000):
    gradient_weight = 0.0
    gradient_bias = 0.0
    for x, target in data:
        error = predict(weight, bias, x) - target
        gradient_weight += 2 * error * x
        gradient_bias += 2 * error
    weight -= learning_rate * gradient_weight / len(data)
    bias -= learning_rate * gradient_bias / len(data)

print(round(weight, 3), round(bias, 3))
