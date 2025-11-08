
---

# 🧠 Python Multiprocessing — Chapter 3

This chapter demonstrates Python’s **`multiprocessing`** module through practical examples, focusing on **process creation, naming, synchronization, management, and termination**.

All scripts use a CPU-bound function `do_something()` (from `do_something.py`) to simulate computational workload.

---

## 1️⃣ `naming_processes.py`

**Purpose:** Name processes explicitly and compare concurrent execution times.

**Key Example:**

```python
p1 = multiprocessing.Process(name='Process 1', target=do_something, args=(1000, out_list1))
p2 = multiprocessing.Process(target=do_something, args=(1000, out_list2))
```

**Insight:** Named and unnamed processes run concurrently. Execution time is significantly reduced compared to sequential runs.

---

## 2️⃣ `spawning_processes.py`

**Purpose:** Dynamically spawn multiple processes using a loop.

**Key Example:**

```python
for i in range(6):
    p = multiprocessing.Process(target=myFunc, args=(i,))
    p.start()
    p.join()
```

**Insight:** Each process handles an independent workload (`i * 1000`), showing efficient task scaling.

---

## 3️⃣ `killing_processes.py`

**Purpose:** Manage a process lifecycle — start, terminate, and join.

**Key Example:**

```python
p.start()
p.terminate()
p.join()
```

**Insight:** Processes can be safely terminated and joined. Exit code confirms proper shutdown.

---

## 4️⃣ `run_background_processes_no_daemons.py`

**Purpose:** Compare **daemon** vs **non-daemon** process behavior.

**Key Example:**

```python
background_process.daemon = True
normal_process.daemon = False
```

**Insight:** Daemon processes terminate when the main program exits; non-daemon processes continue until completion.

---

## 5️⃣ `processes_barrier.py`

**Purpose:** Synchronize processes using **Barrier** and **Lock**.

**Key Example:**

```python
synchronizer = Barrier(2)
serializer = Lock()
Process(name='p1', target=test_with_barrier, args=(synchronizer, serializer)).start()
```

**Insight:** Processes using barriers wait for each other before proceeding, ensuring ordered execution.

---

## 6️⃣ `process_pool.py`

**Purpose:** Use a **process pool** for parallel computation.

**Key Example:**

```python
inputs = list(range(10))
with multiprocessing.Pool(processes=4) as pool:
    outputs = pool.map(function_square, inputs)
```

**Insight:** Pools efficiently distribute workloads across multiple cores, improving performance for CPU-bound tasks.

---

## 🧮 Summary Table

| Script                                 | Purpose                              | Key Result / Observation                 |
| -------------------------------------- | ------------------------------------ | ---------------------------------------- |
| naming_processes.py                    | Naming & parallel execution          | Reduced execution time                   |
| spawning_processes.py                  | Spawning multiple processes          | Independent, scalable workloads          |
| killing_processes.py                   | Process lifecycle management         | Safe start, terminate, join              |
| run_background_processes_no_daemons.py | Daemon vs non-daemon comparison      | Daemon stops early; non-daemon completes |
| processes_barrier.py                   | Synchronization using Barrier & Lock | Ordered and synchronized execution       |
| process_pool.py                        | Parallel execution with Pool         | Efficient workload distribution          |

---

## 🧩 Conclusion

* **Multiprocessing enables true parallelism** for CPU-heavy tasks.
* **Process naming, barriers, and locks** improve manageability and synchronization.
* **Daemon vs non-daemon** distinction affects process lifetime.
* **Pools** allow structured concurrency and efficient core utilization.
* Lifecycle methods (`start()`, `terminate()`, `join()`) provide precise control over process execution.

