# Class Activity 4 — Shared File API

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Partner Name:** [TODO: Partner Name]
- **Partner Student ID:** [TODO: Partner ID]
- **Server Machine Owner:** [TODO: Kriya Mustafa or Partner Name]
- **Server IP Address:** `192.168.71.175`

---

## Task 1: C++ Before Mutex

![C++ before mutex](screenshots/cpp_before_mutex.png)

- Expected score after 20 total client requests: `20`
- Actual score: `2`
- What happened: Multiple detached client-handler threads read the old value of `shared_score.txt` (`A_1..A_10` all read `0` and wrote `1`, then `B_1..B_10` all read `1` and wrote `2`), losing 18 of the 20 increments due to a race condition.

---

## Task 2: C++ After Mutex

![C++ after mutex](screenshots/cpp_after_mutex.png)

- Expected score after 20 total client requests: `20`
- Actual score: `20`
- What changed after adding mutex: `std::lock_guard<std::mutex> lock(file_mutex)` serialized access to `update_score()`, so each thread read the latest value, updated `shared_score.txt`, and released the lock before the next thread entered.

---

## Task 3: Java Before Synchronized

![Java before synchronized](screenshots/java_before_synchronized.png)

- Expected score after 20 total client requests: `20`
- Actual score: `2`
- What happened: Multiple `Thread` instances called `updateScore()` concurrently (`A_1..A_10` all read `0` and wrote `1`, then `B_1..B_10` all read `1` and wrote `2`), resulting in `shared_score.txt` ending at `2` instead of `20`.

---

## Task 4: Java After Synchronized

![Java after synchronized](screenshots/java_after_synchronized.png)

- Expected score after 20 total client requests: `20`
- Actual score: `20`
- What changed after adding synchronized: Marking `updateScore()` as `static synchronized` acquired the `ScoreServerSync.class` monitor lock, ensuring only one thread at a time read and wrote `shared_score.txt`.

---

## Questions

1. **Why should clients send requests to the server instead of writing the file directly?**
   > Centralizing file access in one server creates a single point of control, prevents arbitrary external processes from corrupting the file, and allows the server to enforce validation and synchronization.

2. **Why does the server still have a race condition before mutex or synchronized?**
   > The server spawns a separate thread for each incoming client connection. Without synchronization, those threads execute `update_score()` / `updateScore()` concurrently—reading the same initial score before any thread writes its incremented result back.

3. **In the C++ fixed version, what does `std::lock_guard<std::mutex>` protect?**
   > It protects the critical section inside `update_score()`—specifically the read-modify-write sequence on `shared_score.txt` (`std::ifstream`, `sleep_for`, `score++`, `std::ofstream`)—and automatically unlocks `file_mutex` when the function returns.

4. **In the Java fixed version, what does `synchronized` protect?**
   > `private static synchronized int updateScore(...)` acquires the class-level intrinsic lock (`ScoreServerSync.class`), protecting the entire read-modify-write sequence on `shared_score.txt` so only one thread can execute `updateScore()` at a time.

5. **Why is the final score expected to be 20 when Student A sends 10 requests and Student B sends 10 requests?**
   > `shared_score.txt` starts at `0`, and each of the 20 requests (`10` from Student A + `10` from Student B) is supposed to increment the score by `1`, so `0 + 20 = 20` when updates are properly serialized.

6. **What could happen if two separate servers update the same file at the same time?**
   > An in-process `std::mutex` or `synchronized` lock only coordinates threads **within a single process**. Two separate server processes would not share that lock, so they would still race on `shared_score.txt`, causing lost updates or corrupted/truncated file contents (unless OS-level file locking such as `flock()` or a database is used).

---

## Reflection

> Both C++ (`std::lock_guard<std::mutex>`) and Java (`synchronized`) solve the same critical-section problem using RAII/scoped locking so the lock is always released even if an error occurs. This activity showed that moving file access behind a single API server is not enough on its own—as soon as the server handles clients concurrently with threads, every shared resource must still be protected by a lock.
