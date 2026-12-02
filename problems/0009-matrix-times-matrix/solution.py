import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    A = np.array(a)
    B = np.array(b)
    if np.shape(A)[1] != np.shape(B)[0]:
        return -1
    return A@B