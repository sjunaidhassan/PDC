# README

# Python Thread Synchronization: Lock, RLock, Semaphore & Condition

This project demonstrates how different **thread synchronization primitives** from Python’s `threading` module help safely coordinate access to a shared list. All threads perform computations via the `do_something.py` function.

---

## 🔧 Synchronization Techniques

### 1. Lock

**Purpose:** Allows only one thread at a time to modify a shared resource.

**Observed Behavior:**
Threads executed sequentially without interfering with each other. Final list length matched the expected value of **21**.

**Conclusion:**
Lock ensures safe, exclusive access for basic mutual exclusion.

---

### 2. RLock (Reentrant Lock)

**Purpose:** Lets a thread acquire the same lock multiple times safely.

**Observed Behavior:**
Execution closely resembles Lock; all threads completed correctly, updating the shared list accurately.

**Conclusion:**
Useful in recursive or nested locking scenarios, keeping data thread-safe.

---

### 3. Semaphore

**Purpose:** Limits the number of threads that can access a shared resource concurrently.

**Observed Behavior:**

* Only a set number of threads run at once.
* Threads wait if the limit is reached.
* All updates to the shared list completed correctly, length = 21.

**Conclusion:**
Semaphore controls parallel access while maintaining correctness.

---

### 4. Condition

**Purpose:** Enables threads to wait for specific events or signals before continuing.

**Observed Behavior:**

* Worker threads signal progress.
* A monitoring thread tracks list growth: 7 → 14 → 21.

**Conclusion:**
Condition variables coordinate threads efficiently, suitable for producer-consumer patterns.

---

## 📊 Comparison of Synchronization Primitives

| Primitive | Functionality              | Behavior                                | Data Safety | Recommended Use Case         |
| --------- | -------------------------- | --------------------------------------- | ----------- | ---------------------------- |
| Lock      | Exclusive access           | Sequential execution                    | ✅ Safe      | Basic mutual exclusion       |
| RLock     | Reentrant exclusive access | Same as Lock, allows nested acquisition | ✅ Safe      | Recursive or nested tasks    |
| Semaphore | Limit concurrent threads   | Controlled parallelism                  | ✅ Safe      | Shared limited resources     |
| Condition | Wait/notify coordination   | Event-driven execution                  | ✅ Safe      | Producer-consumer, signaling |

---

## 🧠 Key Takeaways

* All four mechanisms preserve **data integrity**.
* Expected final list length of **21** is achieved consistently.
* Choose primitives based on **concurrency needs**:

  * **Lock/RLock:** Mutual exclusion.
  * **Semaphore:** Control parallel access.
  * **Condition:** Coordinate threads with signals or state changes.

---

## ▶️ How to Run

Execute each example to see synchronization in action:

```bash
python Chapter_02/Lock.py
python Chapter_02/RLock.py
python Chapter_02/Semaphore.py
python Chapter_02/Condition.py
```

