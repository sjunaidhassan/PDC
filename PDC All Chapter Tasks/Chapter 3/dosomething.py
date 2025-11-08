import math

def do_something(task_size, output_buffer):
    """
    Perform a CPU-intensive operation: calculate squares of numbers
    after taking square roots, then store them in a list.
    """
    for num in range(task_size):
        value = math.sqrt(num) ** 2  # simulate heavy computation
        output_buffer.append(value)

if __name__ == "__main__":
    total_results = []
    TASK_SIZE = 10000

    do_something(TASK_SIZE, total_results)
    print(f"✅ Computation complete. Total items calculated: {len(total_results)}")
