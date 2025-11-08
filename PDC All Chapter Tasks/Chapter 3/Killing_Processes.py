import multiprocessing
import time
from dosomething import do_something  # use original function

def task_runner():
    """Function executed by the process."""
    print(" Process initiated...")
    shared_results = multiprocessing.Manager().list()
    do_something(10, shared_results)  # use original function
    print(f" Process completed. Collected {len(shared_results)} results.")

if __name__ == "__main__":
    proc = multiprocessing.Process(target=task_runner)

    print(" Before starting:", proc, "Alive?", proc.is_alive())
    proc.start()
    print(" Process running:", proc, "Alive?", proc.is_alive())

    time.sleep(2)
    proc.terminate()
    print(" Process terminated:", proc, "Alive?", proc.is_alive())

    proc.join()
    print(" Process joined:", proc, "Alive?", proc.is_alive())
    print(" Exit code:", proc.exitcode)
