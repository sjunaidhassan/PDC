import multiprocessing
from multiprocessing import Barrier, Lock, Process
from time import time
from datetime import datetime
from dosomething import do_something

def worker_with_barrier(barrier, lock):
    """Worker process that waits at a barrier before executing the task."""
    proc_name = multiprocessing.current_process().name
    barrier.wait()  # wait for other processes

    timestamp = time()
    with lock:  # serialize print/output
        print(f"🟢 {proc_name} --> {datetime.fromtimestamp(timestamp)}")
        results = []
        do_something(2, results)
        print(f"🟢 {proc_name} results: {results}")

def worker_without_barrier():
    """Worker process that runs without synchronization."""
    proc_name = multiprocessing.current_process().name
    timestamp = time()
    print(f"🔵 {proc_name} --> {datetime.fromtimestamp(timestamp)}")
    results = []
    do_something(2, results)
    print(f"🔵 {proc_name} results: {results}")

if __name__ == "__main__":
    barrier_sync = Barrier(2)
    print_lock = Lock()

    # Processes using barrier synchronization
    Process(name="Proc-A (with_barrier)", target=worker_with_barrier, args=(barrier_sync, print_lock)).start()
    Process(name="Proc-B (with_barrier)", target=worker_with_barrier, args=(barrier_sync, print_lock)).start()

    # Processes running independently
    Process(name="Proc-C (no_barrier)", target=worker_without_barrier).start()
    Process(name="Proc-D (no_barrier)", target=worker_without_barrier).start()
