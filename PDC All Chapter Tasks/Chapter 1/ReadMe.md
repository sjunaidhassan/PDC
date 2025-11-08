###  `README.md`

# Parallel Matrix Multiplication — Threads vs Processes

##  Introduction

This project explores the performance difference between **multithreading** and **multiprocessing** in Python using **NumPy-based matrix multiplication**.
The objective is to understand how Python handles parallelism for **CPU-intensive workloads** and where each approach is most effective.

---

##  Program Description

1. **Matrix Creation**

   * Two square matrices of dimension `500 × 500` are created using random floating-point values from NumPy.
   * You can modify the matrix size by changing the `MATRIX_SIZE` variable in the code.

2. **Computation**

   * The multiplication is done using the `@` operator (`A @ B`), equivalent to `numpy.dot(A, B)`.
   * The script records only a summary value (sum of the resulting matrix) to simulate output collection.

3. **Parallel Execution**

   * **Multiprocessing:** Runs each computation in a separate process, each with its own memory space — ideal for CPU-heavy operations.
   * **Multithreading:** Executes multiple threads sharing memory — better suited for I/O-bound tasks due to Python’s GIL.

---

##  Running the Code

```bash
python main.py
```

You can edit the number of workers inside the script:

```python
WORKERS = 20   # Try 1, 5, 10, 15, or 20
```

The script will automatically execute both multiprocessing and multithreading versions and print the timing summary.

---

##  Sample Results

| Workers | Multiprocessing (s) | Multithreading (s) |
| :-----: | :-----------------: | :----------------: |
|    1    |         0.57        |        0.07        |
|    5    |         0.84        |        0.12        |
|    10   |         1.33        |        0.29        |
|    15   |         1.92        |        0.59        |
|    20   |         4.03        |        0.43        |

---

## 🔍 Performance Discussion

* **Single Worker:**
  Threads run faster since processes have startup overhead.

* **Moderate Workers (5–10):**
  More processes increase overhead due to memory duplication and context switching.
  Threads remain faster but don’t scale well due to the GIL.

* **High Worker Count (15–20):**
  Multiprocessing becomes inefficient because process creation cost outweighs computation.
  Threads show minor fluctuations, often due to OS scheduling rather than true parallel speed-up.

---

##  Insights

| Approach            | Best For                   | Limitations                                  |
| ------------------- | -------------------------- | -------------------------------------------- |
| **Multiprocessing** | Large, CPU-bound workloads | High memory and process management overhead  |
| **Multithreading**  | Small or I/O-bound tasks   | Limited by the Global Interpreter Lock (GIL) |

**Key Takeaways:**

* Match the number of processes roughly to your CPU’s core count.
* Use threads for lightweight or I/O-intensive tasks.
* Use processes when computations dominate runtime and the overhead is justified.

---

##  Dependencies

* Python ≥ 3.9
* NumPy

Install requirements:

```bash
pip install numpy
```

---

## 🧾 Notes

Optionally, you can set a random seed in `matrix_multiplication.py` for reproducible results:

```python
multiply_matrices(matrix_size=500, output=[], seed=42)
```

---

