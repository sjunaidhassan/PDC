import threading
import time
from dosomething import do_something


def worker_task(worker_id: int, task_size: int, shared_data: list, condition: threading.Condition):
    """
    Perform a chunk of CPU-bound work and notify the monitor once done.
    """
    print(f"[Thread-{worker_id}] Starting computation...")
    do_something(task_size, shared_data)

    with condition:
        print(f"[Thread-{worker_id}] Finished work. Notifying monitor.")
        condition.notify()

    print(f"[Thread-{worker_id}] Execution complete.")


def monitor_progress(shared_data: list, condition: threading.Condition, total_expected: int):
    """
    Wait for notifications and report progress whenever new data is added.
    """
    with condition:
        while len(shared_data) < total_expected:
            condition.wait()
            print(f"[Monitor] Processed items so far: {len(shared_data)}")


if __name__ == "__main__":
    NUM_THREADS = 3
    TASK_SIZE = 7
    TOTAL_TASKS = NUM_THREADS * TASK_SIZE

    results = []
    cond_lock = threading.Condition()

    # Create worker and monitor threads
    workers = [
        threading.Thread(target=worker_task, args=(i, TASK_SIZE, results, cond_lock))
        for i in range(NUM_THREADS)
    ]
    monitor_thread = threading.Thread(
        target=monitor_progress, args=(results, cond_lock, TOTAL_TASKS)
    )

    # Start all threads
    monitor_thread.start()
    for t in workers:
        t.start()
        time.sleep(0.4)

    for t in workers:
        t.join()
    monitor_thread.join()

    print("\n✅ All threads have completed.")
    print(f"📈 Total items processed: {len(results)}")
    print("🗒️ Final Result List:", results)
