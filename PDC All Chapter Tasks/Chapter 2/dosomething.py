import math

def do_something(task_length: int, output: list):
    """
    Perform a simulated CPU-intensive calculation.

    Each iteration computes a lightweight mathematical operation
    to emulate computational workload and stores the result.
    """
    for n in range(task_length):
        # Slightly varied computation (equivalent to sqrt(n)**2)
        value = math.pow(math.sqrt(n + 0.0), 2)
        output.append(value)
