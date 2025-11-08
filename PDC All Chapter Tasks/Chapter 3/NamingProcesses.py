import multiprocessing
import time
from dosomething import do_something  # original function

def main():
    task_size = 1000
    results_proc1 = multiprocessing.Manager().list()
    results_proc2 = multiprocessing.Manager().list()

    # Naming the first process for clarity
    proc1 = multiprocessing.Process(name='Worker-1', target=do_something, args=(task_size, results_proc1))
    proc2 = multiprocessing.Process(target=do_something, args=(task_size, results_proc2))

    start = time.time()

    # Start both processes
    proc1.start()
    proc2.start()

    # Wait for both to finish
    proc1.join()
    proc2.join()

    end = time.time()

    print(f"🟢 {proc1.name} output length: {len(results_proc1)}")
    print(f"🟢 Process 2 output length: {len(results_proc2)}")
    print(f"⏱ Total execution time: {end - start:.2f} seconds")

if __name__ == "__main__":
    main()
