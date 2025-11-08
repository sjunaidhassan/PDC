import time
import multiprocessing as mp
import threading
from matrix_multiplication import multiply_matrices


def run_with_multiprocessing(size: int, n_processes: int):
    """Run matrix multiplication using multiprocessing."""
    processes = []
    start = time.time()

    for _ in range(n_processes):
        result = []
        p = mp.Process(target=multiply_matrices, args=(size, result))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    duration = round(time.time() - start, 3)
    print(f"[Multiprocessing] Completed in {duration} seconds")
    return duration


def run_with_multithreading(size: int, n_threads: int):
    """Run matrix multiplication using multithreading."""
    threads = []
    start = time.time()

    for _ in range(n_threads):
        result = []
        t = threading.Thread(target=multiply_matrices, args=(size, result))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    duration = round(time.time() - start, 3)
    print(f"[Multithreading] Completed in {duration} seconds")
    return duration


if __name__ == "__main__":
    MATRIX_SIZE = 500
    WORKERS = 20

    print(f"Starting computation with matrix size = {MATRIX_SIZE} and workers = {WORKERS}\n")

    mp_time = run_with_multiprocessing(MATRIX_SIZE, WORKERS)
    th_time = run_with_multithreading(MATRIX_SIZE, WORKERS)

    print("\n--- Summary ---")
    print(f"Multiprocessing Time : {mp_time} seconds")
    print(f"Multithreading Time  : {th_time} seconds")
