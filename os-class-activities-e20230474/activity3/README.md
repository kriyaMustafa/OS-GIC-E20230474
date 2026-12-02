# Class Activity 3 — Socket Communication & Multithreading

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Date:** December 2, 2026

---

## Task 1: TCP Socket Communication (C)

### Compilation & Execution

![Socket exchange](screenshots/task1_socket_exchange.png)

### Answers

1. **Role of `bind()` / Why client doesn't call it:**
   > `bind()` assigns a specific IP address and well-known port (`8080`) to the server's socket so clients know where to connect. The client does not need to call `bind()` because the OS kernel automatically assigns it an available ephemeral port when `connect()` is called.

2. **What `accept()` returns:**
   > `accept()` returns a **new connected socket file descriptor** dedicated to communicating with that specific client, while the original `server_fd` remains a listening socket for incoming connections.

3. **Starting client before server:**
   > If the client runs before the server is listening, `connect()` fails immediately with `connect: Connection refused` (`ECONNREFUSED`) because nothing is listening on port `8080`.

4. **What `htons()` does:**
   > `htons()` ("host to network short") converts a 16-bit port number from the host's byte order (typically little-endian on x86_64) to network byte order (big-endian), ensuring all machines interpret the port number identically.

5. **Socket call sequence diagram:**
   > ```text
   > Server                                 Client
   > ------                                 ------
   > socket()                               socket()
   > bind()
   > listen()
   > accept()  <--- TCP 3-way handshake --- connect()
   > read()    <--------- "Hello..." ------ send()
   > send()    ---------- "Hello..." -----> read()
   > close()                                close()
   > ```

---

## Task 2: POSIX Threads (C)

### Output — Without Mutex (Race Condition)

![Threads output](screenshots/task2_threads_output.png)

### Output — With Mutex (Correct)

_(Included in the screenshot above)_

### Answers

1. **What is a race condition?**
   > A race condition occurs when multiple threads access and modify shared data (`shared_counter++`) concurrently without synchronization. Because `shared_counter++` is not atomic (read, increment, write), threads overwrite each other's updates, producing a final value less than `400000`.

2. **What does `pthread_mutex_lock()` do?**
   > `pthread_mutex_lock()` acquires the mutex so only one thread can enter the critical section (`shared_counter++`) at a time; other threads block until `pthread_mutex_unlock()` is called. This serializes updates and guarantees the final count is `400000`.

3. **Removing `pthread_join()`:**
   > Without `pthread_join()`, `main()` does not wait for the worker threads and can print `shared_counter` early (showing a much smaller number) or exit the process immediately, terminating all worker threads before they finish.

4. **Thread vs Process:**
   > Threads within the same process share the same virtual address space (code, global/heap data, open file descriptors), whereas separate processes have isolated address spaces. Each thread has its own **stack**, **registers**, **program counter**, and **thread ID (TID)**.

---

## Task 3: Java Multithreading

### ThreadDemo Output

![Java threading](screenshots/task3_java_output.png)

### RunnableDemo Output

```text
Main: creating threads with Runnable interface

[Download] Step 1 (Thread: downloader, ID: 35)
[Process] Step 1 (Thread: processor, ID: 36)
[Upload] Step 1 (Thread: uploader, ID: 37)
[Process] Step 2 (Thread: processor, ID: 36)
[Upload] Step 2 (Thread: uploader, ID: 37)
[Download] Step 2 (Thread: downloader, ID: 35)
[Upload] Step 3 (Thread: uploader, ID: 37)
[Process] Step 3 (Thread: processor, ID: 36)
[Download] Step 3 (Thread: downloader, ID: 35)

Main: all tasks completed.
```

### PoolDemo Output

```text
Main: creating thread pool with 2 threads for 6 tasks

Task 2 started on thread pool-1-thread-2 (ID: 36)
Task 1 started on thread pool-1-thread-1 (ID: 35)
Task 1 completed on thread pool-1-thread-1
Task 2 completed on thread pool-1-thread-2
Task 3 started on thread pool-1-thread-2 (ID: 36)
Task 4 started on thread pool-1-thread-1 (ID: 35)
Task 4 completed on thread pool-1-thread-1
Task 5 started on thread pool-1-thread-1 (ID: 35)
Task 3 completed on thread pool-1-thread-2
Task 6 started on thread pool-1-thread-2 (ID: 36)
Task 5 completed on thread pool-1-thread-1
Task 6 completed on thread pool-1-thread-2

Main: all tasks completed. Pool shut down.
```

### Answers

1. **Thread vs Runnable:**
   > Extending `Thread` creates a subclass directly, which uses up Java's single class inheritance. Implementing `Runnable` separates the task logic from the thread mechanism, allows the class to extend another class, and works cleanly with `ExecutorService` thread pools.

2. **Pool size limiting concurrency:**
   > `Executors.newFixedThreadPool(2)` creates only 2 worker threads. When 6 tasks are submitted, 2 execute immediately while the remaining 4 wait in the pool's task queue until a worker thread becomes free.

3. **thread.join() in Java:**
   > `t.join()` pauses the calling thread (`main`) until thread `t` finishes executing. Without `join()`, `main` prints `"Main thread: all threads finished."` before the worker threads actually complete.

4. **ExecutorService advantages:**
   > `ExecutorService` reuses a bounded pool of threads instead of creating/destroying a new OS thread per task, reducing memory/CPU overhead, preventing thread exhaustion under load, and providing built-in task queuing and lifecycle management.

---

## Task 4: Observing Threads

### Linux — `ps -eLf` Output

```text
[TODO: Paste task2_threads/result_observe_linux.txt]
```

### Linux — htop Thread View

![htop threads](screenshots/task4_htop_threads.png)

### Linux — htop Kernel Threads (tree view, `kthreadd`)

![htop kernel threads](screenshots/task4_htop_kernel_threads.png)

### Linux — Kernel Threads (commands)

![kernel threads](screenshots/task4_kernel_threads.png)

```text
[TODO: Paste the output of `ps -L -o pid,lwp,nlwp,psr,stat,comm -p <PID>` and `ps --ppid 2 -o pid,ppid,psr,comm | head -15`]
```

### Windows — Task Manager

![Task Manager threads](screenshots/task4_taskmanager_threads.jpg)

### Answers

1. **LWP column meaning:**
   > `LWP` stands for **Light Weight Process** — the kernel-level thread ID (TID) that the Linux scheduler assigns to each thread within a process.

2. **/proc/PID/task/ count:**
   > [TODO: Confirm count = `5` (1 main thread + 4 worker threads) matching `NLWP = 5`.]

3. **Extra Java threads:**
   > `java.exe` shows more than 3 threads because the JVM creates internal background threads such as Garbage Collection (GC) threads, JIT compiler threads, Reference Handler, Finalizer, and Signal Dispatcher.

4. **Linux vs Windows thread viewing:**
   > Linux (`ps -eLf`, `ps -L`, `/proc/<PID>/task/`, `htop`) exposes per-thread IDs (`LWP`/`TID`), CPU core (`PSR`), state, and individual thread stacks/stats, whereas Windows Task Manager's Details tab only shows the total `Threads` count per process unless you use `jstack` or Process Explorer.

5. **kthreadd and three kernel threads:**
   > `kthreadd` is the kernel thread daemon with **PID `2`**, which spawns and parents all other kernel threads. [TODO: List 3 observed kernel threads such as `[ksoftirqd/0]`, `[rcu_sched]`, `[kworker/0:0]`, and note they appear in brackets with no user address space.]

6. **TID equal to PID, NLWP and cores:**
   > The **main thread** has `LWP`/`TID` equal to the process `PID`. `NLWP` (Number of Light Weight Processes) is `5` (1 main + 4 workers). [TODO: List the `PSR`/`PROCESSOR` core numbers observed.]

7. **`H` and `K` in htop:**
   > `H` toggles **user-space threads** (without it, only one row per process is shown). `K` toggles **kernel threads** (without it, `kthreadd` and all kernel worker threads are hidden).

---

## Reflection

> Understanding how sockets work (`bind`, `listen`, `accept`, `connect`) and how the OS schedules both user threads (`pthread_create`, `Thread`) and kernel threads (`kthreadd`) makes concurrency concrete. Seeing `LWP`, `NLWP`, and `PSR` in `ps`/`htop` and race conditions without a mutex showed why synchronization and thread pools matter in real systems.
