# OS Lab 5 Submission

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Ubuntu username on the server:** `gic-kriya-mustafa`
- **My values** (`oslab values lab5`): `id_a = 4`, `id_b = 7`, `steps_a = 4`, `steps_b = 2`

---

## Core 1: Two-Worker Program (`two_workers.c`)

- Added `pthread_join(ta, NULL)` and `pthread_join(tb, NULL)` in `main` and checked every return code (`if (rc) { fprintf(stderr, ...); return 1; }`).
- Placed `printf("A result=%d B result=%d\n", a.result, b.result);` **after** both `pthread_join` calls so `main` never reads `a.result` or `b.result` before the worker threads finish writing their totals.
- **Why the print order of `worker 4 finished` and `worker 7 finished` does not matter:** Both worker threads run concurrently without ordering between them, but `pthread_join` guarantees both have completed before `main` prints the final result line.

---

## Core 2: Test and Change (`normal.txt` & `changed.txt`)

- **Normal run (`evidence/normal.txt`):** Compiled with `gcc -Wall -Wextra -pthread threads/two_workers.c -o threads/two_workers` (0 warnings) and ran under `timeout 5`. Output: `A result=16 B result=14`, `exit=0`.
- **Changed run (`evidence/changed.txt`):** Tested `threads/changed.c` with `a` set to `0` steps and `b` set to `1` step (preserving `id_a = 4` and `id_b = 7`). Even a 0-step worker thread must still be joined. Output: `A result=0 B result=7`, `exit=0`.

---

## Thread Memory, Completion Synchronization & Mutual Exclusion

- **Shared address space & safe reads after `join`:** POSIX threads within the same process share the same virtual address space, so `main` can directly read `a.result` and `b.result`. `pthread_join` establishes a happens-before synchronization point ensuring each worker's writes are complete and visible to `main`.
- **Why `nanosleep` is not synchronization:** A fixed delay only slows execution; OS thread scheduling is non-deterministic, so delays cannot guarantee ordering or completion.
- **Shared mutable state (`trace.csv`):** Joining threads at the end only synchronizes thread termination—it does not provide mutual exclusion. If two workers concurrently read, increment, and write the same shared variable without a mutex or atomic operation, interleaved execution causes lost updates (a data race).
