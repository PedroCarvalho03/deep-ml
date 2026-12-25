import numpy as np

def calculate_dot_product(vec1, vec2):
    """
    Calculate the dot product of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The dot product of the two vectors.
    """
    # Your code here

    dot_product = 0
    if len(vec1) == len(vec2):
        for row in range(len(vec1)):
            dot_product += (vec1[row]*vec2[row])
        return dot_product
