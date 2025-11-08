import threading
import time
from dosomething import do_something


def worker_job(worker_id: int, task_count: int, results: list, semaphore: threading.Semaphore):
    """
    Each thread must acquire a semaphore permit before performing work.
    Demonstrates controlled concurrent execution.
    """
    print(f"[Thread-{worker_id}] Waiting for permit...")
    with semaphore:
        print(f"[Thread-{worker_id}] Permit acquired. Running task...")
        do_something(task_count, results)
        print(f"[Thread-{worker_id}] Task finished, releasing permit.")


if __name__ == "__main__":
    NUM_THREADS = 3
    WORK_UNITS = 7
    MAX_CONCURRENT = 2  # two threads can run at the same time

    output_buffer = []
    sem_lock = threading.Semaphore(MAX_CONCURRENT)

    threads = [
        threading.Thread(target=worker_job, args=(i, WORK_UNITS, output_buffer, sem_lock))
        for i in range(NUM_THREADS)
    ]

    for t in threads:
        t.start()
        time.sleep(0.2)  # small delay for smoother log output

    for t in threads:
        t.join()

    print("\n All threads completed successfully.")
    print(f" Total items processed (Semaphore): {len(output_buffer)}")
    print(" Output buffer contents:", output_buffer)
