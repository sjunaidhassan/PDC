import multiprocessing
import time
from dosomething import do_something

def task_runner():
    """Simulate a CPU-bound task and demonstrate daemon vs non-daemon process."""
    proc_name = multiprocessing.current_process().name
    print(f"[{proc_name}] Starting task...")

    results = multiprocessing.Manager().list()

    if proc_name == "BackgroundTask":
        do_something(5, results)
    else:
        do_something(10, results)

    time.sleep(1)
    print(f"[{proc_name}] Task complete.")

if __name__ == "__main__":
    # Daemon process runs in the background
    bg_process = multiprocessing.Process(
        name="BackgroundTask",
        target=task_runner,
        daemon=True
    )

    # Normal process runs in the foreground
    fg_process = multiprocessing.Process(
        name="ForegroundTask",
        target=task_runner,
        daemon=False
    )

    bg_process.start()
    fg_process.start()

    # Wait with timeout for background process
    bg_process.join(timeout=2)
    fg_process.join()

    print("All processes handled.")
    print(f"Background process alive: {bg_process.is_alive()}")