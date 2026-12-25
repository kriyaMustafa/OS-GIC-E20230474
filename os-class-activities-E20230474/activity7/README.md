# Class Activity 7 - Reasoning About Deadlock

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **My personalization:** `a = 4` (last digit of `E20230474`), `b = 7` (second-to-last digit)

---

## Task 1 — Resource Allocation Graphs (Single-Instance)

### Part A

**Graph 1 — my prediction:**
- **Cycle?** Yes: `P0 → R1 → P1 → R2 → P2 → R0 → P0`.
- **Deadlocked?** Yes. Every resource (`R0`, `R1`, `R2`) is single-instance, and every process holds one resource while waiting for the next in the cycle, so no process can finish.

![Graph 1](screenshots/task1_graph1.png)

Matched the tool? Yes — `rag-deadlock.html` reported **Deadlock detected** with cycle `P0 → R1 → P1 → R2 → P2 → R0 → P0`.

**Graph 2 — my prediction:**
- **Cycle?** No.
- **Deadlocked?** No. `P2` holds `R2` (`R2 → P2`) and has no outgoing request edge, so `P2` finishes first and releases `R2`. Then `P1` acquires `R2`, finishes, and releases `R1`. Finally `P0` acquires `R1`, finishes, and releases `R0`.

![Graph 2](screenshots/task1_graph2.png)

Matched the tool? Yes — `rag-deadlock.html` reported **No deadlock** (no cycle found).

### Part B

**(i) Deadlocked 3×3 graph** — edges used: `R0 → P0`, `P0 → R2`, `R2 → P2`, `P2 → R1`, `R1 → P1`, `P1 → R0`. This creates a single-instance cycle passing through all three processes (`P0 → R2 → P2 → R1 → P1 → R0 → P0`), so all three block permanently.

![Built deadlock](screenshots/task1_build_deadlock.png)

**(ii) No-cycle graph (≥4 nodes, ≥1 request)** — edges used: `R0 → P0`, `P0 → R1`, `R1 → P1` (4 nodes: `P0`, `P1`, `R0`, `R1`). `P0` is waiting for `R1`, but `P1` holds `R1` without waiting for anything, so `P1` finishes and unblocks `P0` with no cycle.

![Built no-cycle](screenshots/task1_build_nocycle.png)

---

## Task 2 — Cycle ≠ Deadlock (Multi-Instance RAG)

**Warm-up (built-in examples)**
1. **Why the "Cycle, NO deadlock" example is not deadlocked:** Even though a cycle exists, one of the resources in the cycle has an extra/spare instance held by a process that is not waiting for anything (or is available). That process can finish and release its allocation, breaking the cycle and allowing the remaining processes to reduce.
2. **The single change that causes deadlock:** Adding a request edge from the previously unblocked process (or removing the spare instance) consumes the last available path to finish, so no process satisfies `Request ≤ Work`.

**Part A — given scenario**
- `Total = (2, 1, 2)`
- `Σ Allocation`: `R1 = 1 + 0 + 1 = 2`, `R2 = 0 + 1 + 0 = 1`, `R3 = 0 + 1 + 1 = 2` → `Σ Allocation = (2, 1, 2)`
- **Available** = `Total − Σ Allocation` = `(2 − 2, 1 − 1, 2 − 2)` = **`(0, 0, 0)`**
- **The cycle (as a path):** `P1 → R2 → P2 → R1 → P1` (`P1` waits for `R2` held by `P2`; `P2` waits for `R1` held by `P1` and `P3`).
- **Process that can still finish + why:** `P3` is not waiting for any resource (`Request = (0, 0, 0) ≤ Work (0, 0, 0)`), so `P3` finishes first and releases `(1, 0, 1)`, freeing an instance of `R1` for `P2`.

| Step | Process chosen | Why `Request ≤ Work`? | `Work` after release |
|------|----------------|-----------------------|----------------------|
| 1 | `P3` | `(0, 0, 0) ≤ (0, 0, 0)` | `(0, 0, 0) + (1, 0, 1) = (1, 0, 1)` |
| 2 | `P2` | `(1, 0, 0) ≤ (1, 0, 1)` | `(1, 0, 1) + (0, 1, 1) = (1, 1, 2)` |
| 3 | `P1` | `(0, 1, 0) ≤ (1, 1, 2)` | `(1, 1, 2) + (1, 0, 0) = (2, 1, 2)` |

Conclusion: **NOT deadlocked** — finishing order = `P3, P2, P1`.

![Given scenario](screenshots/task2_given_nodeadlock.png)

**After changing `P3`'s request to `0 1 0`:**
- **Prediction:** **DEADLOCKED.** `Work` starts at `(0, 0, 0)`. `P1` requests `(0, 1, 0)`, `P2` requests `(1, 0, 0)`, and `P3` now also requests `(0, 1, 0)`. Previously `P3` could start the reduction with `(0, 0, 0) ≤ Work`, but now no process satisfies `Request ≤ Work` because `R2` has `0` available units (its only instance is held by `P2`).

![Given scenario, deadlock](screenshots/task2_given_deadlock.png)

**Part B — my own scenario**
- Setup (`R1 = 2, R2 = 1`; `P1` holds `(1, 0)` and requests `(0, 1)`; `P2` holds `(0, 1)` and requests `(1, 0)`; `P3` holds `(1, 0)` and requests `(0, 0)`): `Available = (0, 0)`. Cycle `P1 → R2 → P2 → R1 → P1` exists, but `P3` finishes first and releases `R1`, so **NOT deadlocked**.

![Cycle, no deadlock](screenshots/task2_cycle_nodeadlock.png)

- **My change that caused deadlock + why:** Changed `P3`'s request from `(0, 0)` to `(0, 1)` (or reduced `R1` total from `2` to `1` without `P3`). With `P3` requesting `(0, 1)` and `Available = (0, 0)`, `P3` can no longer satisfy `Request ≤ Work`, so no process can start the reduction → **DEADLOCKED**.

![Deadlock](screenshots/task2_deadlock.png)

---

## Task 3 — Banker's Algorithm (my personalized scenario)

- `a = 4`, `b = 7`
- `Max[P0][A] = 7 + (4 mod 3) = 7 + 1 = 8`
- `Max[P2][C] = 2 + (7 mod 4) = 2 + 3 = 5`

**Need matrix (`Need = Max − Allocation`):**

| Process | Allocation (`A B C`) | Max (`A B C`) | Need (`A B C`) |
|---------|----------------------|---------------|----------------|
| `P0` | `0 1 0` | `8 5 3` | **`8 4 3`** |
| `P1` | `2 0 0` | `3 2 2` | **`1 2 2`** |
| `P2` | `3 0 2` | `9 0 5` | **`6 0 3`** |

- **Available:** `Total − Σ Allocation` = `(10, 5, 7) − (0+2+3, 1+0+0, 0+0+2)` = `(10, 5, 7) − (5, 1, 2)` = **`(5, 4, 5)`**

**Safety trace (by hand, starting `Work = (5, 4, 5)`):**

| Step | Process chosen | Why `Need ≤ Work`? | `Work` after release |
|------|----------------|--------------------|----------------------|
| 1 | `P1` | `(1, 2, 2) ≤ (5, 4, 5)` | `(5, 4, 5) + (2, 0, 0) = (7, 4, 5)` |
| 2 | `P2` | `(6, 0, 3) ≤ (7, 4, 5)` | `(7, 4, 5) + (3, 0, 2) = (10, 4, 7)` |
| 3 | `P0` | `(8, 4, 3) ≤ (10, 4, 7)` | `(10, 4, 7) + (0, 1, 0) = (10, 5, 7)` |

Conclusion: **SAFE — safe sequence = `<P1, P2, P0>`** (`P0` needs `8` of `A` so it cannot run before `P2` releases `3` of `A`).

![Safety check](screenshots/task3_safety.png)

Matched the tool? Yes — `bankers-algorithm.html` confirmed **State is SAFE** with sequence `P1 → P2 → P0`.

**Request I predicted GRANTED:** `P1` requests `(1, 0, 2)`
1. `Request (1, 0, 2) ≤ Need[P1] (1, 2, 2)` → Pass
2. `Request (1, 0, 2) ≤ Available (5, 4, 5)` → Pass
3. Tentative state: `Available = (4, 4, 3)`, `Alloc[P1] = (3, 0, 2)`, `Need[P1] = (0, 2, 0)`. Safety check: `P1` (`(0,2,0) ≤ (4,4,3)`) → `Work = (7,4,5)` → `P2` (`(6,0,3) ≤ (7,4,5)`) → `Work = (10,4,7)` → `P0` (`(8,4,3) ≤ (10,4,7)`) → `Work = (10,5,7)`. Safe sequence `<P1, P2, P0>` → **GRANTED**.

![Grant](screenshots/task3_request_grant.png)

**Request I predicted DENIED:** `P2` requests `(5, 0, 3)`
1. `Request (5, 0, 3) ≤ Need[P2] (6, 0, 3)` → Pass
2. `Request (5, 0, 3) ≤ Available (5, 4, 5)` → Pass
3. Tentative state: `Available = (0, 4, 2)`, `Alloc[P2] = (8, 0, 5)`, `Need[P2] = (1, 0, 0)`. Safety check (`Work = (0, 4, 2)`): `P0` needs `8 > 0` of `A`, `P1` needs `1 > 0` of `A`, and `P2` needs `1 > 0` of `A`. No process can satisfy `Need ≤ Work` → **UNSAFE → DENIED** (fails Check 3).

![Deny](screenshots/task3_request_deny.png)

---

## Task 4 — Semaphores and Deadlock

**Case 1 (`s1=1, s2=1, s3=1`) — my answer:** **NO** (cannot deadlock).
Every process acquires semaphores in strictly increasing numeric order (`P1`: `s1 → s2`; `P2`: `s2 → s3`; `P3`: `s1 → s2 → s3`). Because no process ever holds a higher-numbered semaphore while waiting for a lower-numbered one, a circular wait cannot form.
![Case 1](screenshots/task4_case1.png)
Tool confirmed? Yes — `rag-deadlock.html` reported **No deadlock** (no cycle found).

**Case 2 (`s1=1, s2=1, s3=1`, `P3` takes `s2 → s3 → s1`) — my answer:** **YES** (can deadlock).
Interleaving: `P1` runs `wait(s1)` (holds `s1`), `P3` runs `wait(s2)` and `wait(s3)` (holds `s2, s3`). Then `P1` blocks at `wait(s2)` and `P3` blocks at `wait(s1)`, forming the wait-for cycle `P1 → s2 → P3 → s1 → P1`.
![Case 2](screenshots/task4_case2.png)
Tool confirmed? Yes — `rag-deadlock.html` reported **Deadlock detected** with cycle `P0 → R1 → P2 → R0 → P0`.

**Case 3 (`s1=2, s2=1, s3=1`, same code as Case 2) — my answer:** **NO** (cannot deadlock).
Because `s1` has **2 instances**, `P3`'s `wait(s1)` no longer blocks even while `P1` holds one unit of `s1`. `P3` acquires the second unit of `s1`, finishes, and releases `s1`, `s3`, and `s2`, unblocking `P1` and `P2`.
![Case 3](screenshots/task4_case3.png)
Tool confirmed? Yes — `deadlock-detection.html` reported **No deadlock (cycle ≠ deadlock)**; the spare instance of `s1` lets `P3` proceed and release its resources.

---

## Task 5 — Applied Concepts

1. **Four necessary conditions for deadlock (original example — two chefs in a single-burner kitchen):**
   - *Mutual exclusion:* Only one chef can use the single blender or the single frying pan at a time.
   - *Hold and wait:* Chef A holds the frying pan while waiting for the blender; Chef B holds the blender while waiting for the pan.
   - *No preemption:* Neither chef can force the other to drop their utensil mid-recipe.
   - *Circular wait:* Chef A waits for Chef B (blender), and Chef B waits for Chef A (pan).
   - *Easiest to remove:* **Circular wait** (by requiring every chef to always grab the pan before the blender). Cost: slightly less flexibility/concurrency when a chef only needs the blender first.

2. **Single-instance vs multi-instance cycle:**
   > In a single-instance RAG, each resource has only 1 unit, so every process in a cycle is waiting on a unit held exclusively by another process in that cycle (guaranteeing deadlock). In a multi-instance system, another instance of a resource in the cycle may be available or held by a process *outside* the cycle that can finish and release it, breaking the wait.

3. **Unsafe state vs deadlocked state:**
   > A deadlocked state means processes are currently stuck waiting for each other and cannot proceed, whereas an unsafe state means the OS can no longer guarantee a safe sequence if processes request their remaining maximums. *Example:* Two processes each have `Max = 4` of a `4`-unit resource and currently hold `2` units each (`Available = 0`—wait: `Available = 1` with `Total = 5`, holding `2` each): neither is blocked yet, so they are not deadlocked, but if both request `2` more units, neither can finish.

4. **Deadlock avoidance (Banker's) vs detection + recovery:**
   > *Banker's avoidance* prevents deadlock proactively at every request, at the cost of requiring advance `Max` declarations and `O(m·n²)` safety checks per request (best for small, predictable embedded/real-time systems). *Detection + recovery* allows free allocation and periodically checks for cycles/deadlocks, at the cost of periodic detection overhead and rolling back/killing victim processes when a deadlock occurs (best for databases and general-purpose OSes).

5. **Why Banker's requires `Max` in advance:**
   > To simulate whether *every* process can still finish in the worst case (`Need = Max − Allocation`), the algorithm must know each process's maximum possible demand up front. In real-world systems, dynamic workloads (like web servers or interactive apps) rarely know their peak resource needs in advance, making strict `Max` declarations impractical.

---

## Reflection

> This activity made clear why a cycle in a resource graph only guarantees deadlock when resources are single-instance—in multi-instance systems, one free or releasable unit outside the cycle allows reduction to unwind the entire graph. Comparing Banker's avoidance with detection + recovery also showed why general-purpose OSes and databases prefer detection/timeouts or lock ordering over requiring every program to declare its maximum resource demand up front.
