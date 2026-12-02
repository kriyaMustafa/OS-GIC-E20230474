# Class Activity 5 - Semaphores

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Programming Language Used:** Python 3 (`threading.Semaphore`, `threading.Thread`)

## How to Run

```bash
# Task 1A (stops automatically when an unsafe error is detected)
python3 task1_particles/particles_before.py

# Task 1B (runs continuously; press Ctrl+C to stop)
python3 task1_particles/particles_after.py

# Task 2A (unpredictable letter ordering)
python3 task2_hello/hello_before.py

# Task 2B (always prints HELLO)
python3 task2_hello/hello_after.py
```

---

## Task 1A: Particle Pair Buffer Before Semaphores

![Particle simulation before semaphores](screenshots/task1_before_semaphore.png)

- What error or incorrect behavior appeared: `Pairs are incorrect (M1-1-P1 + M2-1-P1)` followed by `Pairs are incorrect` (and the program stopped immediately).
- Why did this happen without semaphore protection: Without `empty_pairs`, `full_pairs`, and `mutex` semaphores, multiple producers appended `P1` and `P2` non-consecutively (mixing pairs across machines) and/or the consumer popped from an empty buffer before a full pair was ready.

---

## Task 1B: Particle Pair Buffer After Semaphores

![Particle simulation after semaphores](screenshots/task1_after_semaphore.png)

- Number of producer machines: `3` (`M1`, `M2`, `M3`)
- Buffer capacity: `100` particles (`50` particle pairs)
- Semaphores used: `empty_pairs` (initial `50`), `full_pairs` (initial `0`), `mutex` (initial `1`)
- Produced pair count shown in screenshot: `44`
- Packaged pair count shown in screenshot: `12`
- Did any error appear during normal operation? `No`

---

## Task 2A: HELLO Before Semaphores

![HELLO before semaphores](screenshots/task2_before_semaphore.png)

- Output before semaphore ordering: `OLHLE`
- Why this output can be wrong or unpredictable: Without semaphores, the OS scheduler runs all three threads concurrently in any order, so `O`, `L`, `H`, and `E` interleave unpredictably.

---

## Task 2B: HELLO After Semaphores

![HELLO after semaphores](screenshots/task2_after_semaphore.png)

- Processes or threads used: `3` threads (`process1` prints `H`/`E`, `process2` prints `L`/`L`, `process3` prints `O`)
- Semaphores used: `start_h` (`1`), `after_e` (`0`), `after_l1` (`0`), `after_l2` (`0`)
- Final output: `HELLO`

---

## Questions

1. **In Task 1, why does a producer need to wait before adding a pair to the buffer?**
   > A producer must wait on `empty_pairs` (initialized to `50`) so it never adds a pair when the buffer already holds `100` particles (`50` pairs), preventing buffer overflow, and must wait on `mutex` so `P1` and `P2` are placed in consecutive slots atomically.

2. **In Task 1, why does the consumer need to wait before removing a pair from the buffer?**
   > The consumer must wait on `full_pairs` (initialized to `0`) so it never tries to fetch from an empty buffer (underflow), and must wait on `mutex` so it does not read while a producer is halfway through writing `P1` and `P2`.

3. **Which semaphore protects the critical section in your particle buffer program?**
   > `mutex` (`threading.Semaphore(1)`) protects the critical section where `buffer`, `produced_pairs`, and `packaged_pairs` are read and modified.

4. **How does your program verify that `P1` and `P2` belong to the same pair?**
   > `same_pair(p1, p2)` checks that `p1` ends with `"-P1"`, `p2` ends with `"-P2"`, and their machine+pair prefix (`p1.rsplit("-", 1)[0] == p2.rsplit("-", 1)[0]`, e.g. `M2-17`) matches.

5. **In Task 2, why can the program print letters in the wrong order without semaphores?**
   > All three threads start concurrently and the OS thread scheduler can switch between them at any moment, so whichever thread gets CPU time first prints first.

6. **Which semaphore or synchronization step forces `H` to print before `E`, `L`, `L`, and `O`?**
   > `start_h` (initialized to `1`) lets `process1` print `H` and `E` first, then `after_e.release()` unblocks `process2` to print the first and second `L` (coordinated via `after_l1`), and finally `after_l2.release()` unblocks `process3` to print `O`.

7. **What could cause deadlock in either of your simulations?**
   > In Task 1, acquiring `mutex` *before* `empty_pairs` or `full_pairs` could deadlock (a producer holding `mutex` while waiting for `empty_pairs` blocks the consumer from acquiring `mutex` to free a slot). In Task 2, waiting on a semaphore that is never released (e.g., forgetting `after_e.release()` or reversing `acquire`/`release` order) would deadlock the waiting threads forever.

---

## Reflection

> Semaphores handle both **resource counting** (`empty_pairs`/`full_pairs` in Task 1) and **execution ordering** (`after_e`/`after_l1`/`after_l2` in Task 2). Seeing `particles_before.py` mix pairs or hit an empty buffer and `hello_before.py` scramble `HELLO` made it clear why acquiring counting semaphores before `mutex` is essential to prevent both race conditions and deadlocks.
