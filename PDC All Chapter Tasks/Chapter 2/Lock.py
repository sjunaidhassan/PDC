import threading
import time
from dosomething import do_something


def worker_thread(thread_id: int, items: int, shared_output: list, lock: threading.Lock):
    """
    Perform a section of CPU-bound work under lock protection.
    """
    print(f"[Thread-{thread_id}] Starting task...")
    with lock:
        do_something(items, shared_output)
    print(f"[Thread-{thread_id}] Finished task.")


if __name__ == "__main__":
    NUM_THREADS = 3
    ITEMS_PER_THREAD = 7
    results = []
    lock_guard = threading.Lock()

    threads = [
        threading.Thread(target=worker_thread, args=(i, ITEMS_PER_THREAD, results, lock_guard))
        for i in range(NUM_THREADS)
    ]

    # Launch threads with slight delay for better visibility
    for t in threads:
        t.start()
        time.sleep(0.4)

    for t in threads:
        t.join()

    print("\n✅ All worker threads have completed.")
    print(f"📈 Total items added (Lock): {len(results)}")
    print("🗒️ Result list:", results)
