import threading
import time
from dosomething import do_something


def perform_task(thread_id: int, work_size: int, results: list, rlock: threading.RLock):
    """
    Each thread uses a re-entrant lock (RLock) to ensure thread-safe access.
    Demonstrates nested locking capability.
    """
    print(f"[Worker-{thread_id}] Starting task...")

    # Acquire the same lock twice to illustrate RLock re-entry
    with rlock:
        with rlock:
            do_something(work_size, results)

    print(f"[Worker-{thread_id}] Task finished.")


if __name__ == "__main__":
    NUM_THREADS = 3
    TASK_LOAD = 7

    output_data = []
    recursive_lock = threading.RLock()

    threads = [
        threading.Thread(target=perform_task, args=(i, TASK_LOAD, output_data, recursive_lock))
        for i in range(NUM_THREADS)
    ]

    # Launch worker threads with a slight stagger
    for t in threads:
        t.start()
        time.sleep(0.4)

    for t in threads:
        t.join()

    print("\n All threads finished successfully.")
    print(f"Total items generated (RLock): {len(output_data)}")
    print("Output Data:", output_data)
