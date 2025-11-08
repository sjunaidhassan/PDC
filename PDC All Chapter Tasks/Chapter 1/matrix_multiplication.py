import numpy as np

def multiply_matrices(matrix_size: int, output: list, seed: int | None = None):
    """
    Generate two random matrices of the given size, multiply them,
    and append the sum of all elements in the result to the output list.
    """
    if seed is not None:
        np.random.seed(seed)

    # Generate random matrices A and B
    mat_a = np.random.random((matrix_size, matrix_size))
    mat_b = np.random.random((matrix_size, matrix_size))

    # Perform matrix multiplication using @ operator
    product = mat_a @ mat_b

    # Append a summary metric (sum of all elements)
    total_sum = float(np.sum(product))
    output.append(total_sum)
