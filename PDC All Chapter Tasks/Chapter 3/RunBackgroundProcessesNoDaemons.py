import multiprocessing
import time
from dosomething import do_something

def task_runner():
    """Demonstrates the difference between daemon and non-daemon processes."""
    proc_name = multiprocessing.current_process().name
    print(f"[{proc_name}] Starting task...")

    if proc_name == "BackgroundTask":
        # Simulate background work with a simple counter
        for i in range(5):
            print(f"[{proc_name}] Step {i}")
            time.sleep(0.3)
    else:
        # Foreground process runs CPU-bound task
        results = []
        do_something(3, results)
        print(f"[{proc_name}] Computed results: {results}")
        time.sleep(1)

    print(f"[{proc_name}] Task complete.\n")

if __name__ == "__main__":
    # Daemon background process
    bg_process = multiprocessing.Process(
        name="BackgroundTask",
        target=task_runner,
        daemon=True
    )

    # Non-daemon foreground process
    fg_process = multiprocessing.Process(
        name="ForegroundTask",
        target=task_runner,
        daemon=False
    )

    bg_process.start()
    fg_process.start()

    # Wait for processes; background process has timeout
    bg_process.join(timeout=2)
    fg_process.join()

    print("All processes finished.")
