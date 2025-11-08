import multiprocessing
from dosomething import do_something

def compute_square(value):
    """Compute square after doing a small CPU-bound task."""
    temp_results = []
    do_something(2, temp_results)  # simulate CPU-heavy work
    return value ** 2

if __name__ == "__main__":
    data_items = list(range(10))

    # Create a pool with 4 worker processes
    with multiprocessing.Pool(processes=4) as pool:
        squared_values = pool.map(compute_square, data_items)

    print("Computed squares using process pool:", squared_values)
