import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    probabilities = []
    squared = []
    for x, y in zip(features, labels):
        z = sum(w * x_i for w, x_i in zip(weights, x)) + bias
        if z > 0:
            prob = 1.0 / (1.0 + math.exp(-z))
        else:
            exp_z = math.exp(z)
            prob = exp_z / (1.0 + exp_z)
        probabilities.append(round(prob,4))
        squared.append((prob-y)**2)
    mse = round(sum(squared) / len(labels), 4) if labels else 0.0
    return probabilities, mse