import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    if not scores:
        return []
    max_score = max(scores)
    exps = [math.exp(z - max_score) for z in scores]
    s = sum(exps)
    return [e / s for e in exps]