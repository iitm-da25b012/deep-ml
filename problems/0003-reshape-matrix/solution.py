import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    A = np.array(a)
    c,b = new_shape
    try: 
        reshaped_matrix = A.reshape(c,b)
        return reshaped_matrix.tolist()
    except ValueError:
        return []