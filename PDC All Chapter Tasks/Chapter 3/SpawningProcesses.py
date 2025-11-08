import multiprocessing
from dosomething import do_something

def worker_task(index: int):
    """Simulate a CPU-bound task in a separate process."""
    print(f"[Process-{index}] Starting...")
    out_list = multiprocessing.Manager().list()
    
    # Each process computes i*1000 results
    do_something(index * 1000, out_list)
    
    print(f"[Process-{index}] Finished with {len(out_list)} results.\n")

if __name__ == "__main__":
    processes = []

    # Spawn 6 processes
    for i in range(6):
        p = multiprocessing.Process(target=worker_task, args=(i,))
        processes.append(p)
        p.start()

    # Wait for all processes to complete
    for p in processes:
        p.join()

    print("✅ All processes completed.")
