# Class Activity 2 — Processes & Inter-Process Communication

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Date:** December 2, 2026

---

## Task 1: Process Creation on Linux (fork + exec)

### Compilation & Execution

Screenshot of compiling and running `forkchild.c`:

![Task 1 - Compile & Run](screenshots/task1_compile_run.png)

### Process Tree

Screenshot of the parent-child process tree (using `ps --forest`, `pstree`, or `htop` tree view):

![Task 1 - Process Tree](screenshots/task1_process_tree.png)

### Output

```
total 36
drwxrwxr-x 2 gic-kriya-mustafa gic-kriya-mustafa  4096 Dec  2 15:34 .
drwxrwxr-x 7 gic-kriya-mustafa gic-kriya-mustafa  4096 Dec  2 15:33 ..
-rw-rw-r-- 1 gic-kriya-mustafa gic-kriya-mustafa   533 Dec  2 15:34 command_used_forkchild.txt
-rwxrwxr-x 1 gic-kriya-mustafa gic-kriya-mustafa 16392 Dec  2 15:33 forkchild
-rw-rw-r-- 1 gic-kriya-mustafa gic-kriya-mustafa  1104 Dec  2 15:33 forkchild.c
-rw-rw-r-- 1 gic-kriya-mustafa gic-kriya-mustafa     0 Dec  2 15:34 result_forkchild.txt
Parent process (PID: 180318) — creating child...
Parent: waiting for child (PID: 180319) to finish...
Parent: child exited with status 0
Parent: done.
```

### Questions

1. **What does `fork()` return to the parent? What does it return to the child?**

   > `fork()` returns the **child's PID** (a positive integer) to the parent process, `0` to the newly created child process, and `-1` to the parent if process creation fails.

2. **What happens if you remove the `waitpid()` call? Why might the output look different?**

   > Without `waitpid()`, the parent does not wait for the child to finish and may exit immediately while the child is still sleeping or running `ls -la`. As a result, the shell prompt can return early, the child's output may interleave with or appear after the parent exits, and the child is temporarily orphaned and adopted by `init`/`systemd` (PID 1).

3. **What does `execlp()` do? Why don't we see "execlp failed" when it succeeds?**

   > `execlp()` replaces the current process's memory image (code, data, stack) with the new program (`ls -la`), searching `PATH` for the executable. Because the original program's code is completely overwritten, execution starts at `ls`'s `main()` and never returns to the lines after `execlp()` unless an error occurs.

4. **Draw the process tree for your program (parent → child). Include PIDs from your output.**

   > ```
   > forkchild (PID: 180318)
   >  └── forkchild / ls -la (PID: 180319, PPID: 180318)
   > ```

5. **Which command did you use to view the process tree (`ps --forest`, `pstree`, or `htop`)? What information does each column show?**

   > I used `ps -ef --forest`. The columns show: `UID` (process owner), `PID` (process ID), `PPID` (parent PID), `C` (CPU utilization), `STIME` (start time), `TTY` (controlling terminal), `TIME` (cumulative CPU time), and `CMD` (command with tree indentation).

---

## Task 2: Process Creation on Windows

### Compilation & Execution

Screenshot of compiling and running `winprocess.c`:

![Task 2 - Compile & Run](screenshots/task2_compile_run.jpg)

### Task Manager Screenshots

Screenshot showing process tree in the **Processes** tab (mspaint nested under your program):

![Task 2 - Task Manager Tree](screenshots/task2_taskmanager_tree.png)

Screenshot showing PID and Parent PID in the **Details** tab:

![Task 2 - Task Manager Details](screenshots/task2_taskmanager_details.jpg)

### Questions

1. **What is the key difference between how Linux creates a process (`fork` + `exec`) and how Windows does it (`CreateProcess`)?**

   > Linux splits process creation into two steps: `fork()` duplicates the calling process, and `exec()` replaces the child's image with a new program. Windows combines both into a single call, `CreateProcess()`, which directly creates a new process and loads the specified executable without cloning the parent's address space.

2. **What does `WaitForSingleObject()` do? What is its Linux equivalent?**

   > `WaitForSingleObject(pi.hProcess, INFINITE)` blocks the parent process until the child process handle is signaled (i.e., `mspaint.exe` terminates). Its Linux equivalent is `wait()` or `waitpid()`.

3. **Why do we need to call `CloseHandle()` at the end? What happens if we don't?**

   > `CloseHandle()` releases the parent's kernel object handles for the child process and its primary thread. If we don't close them, those kernel handles leak until the parent process exits, preventing the OS from fully freeing the process/thread kernel objects while the parent is still running.

4. **In Task Manager, what was the PID of your parent program and the PID of mspaint? Do they match your program's output?**

   > My parent program `winprocess.exe` had **PID `27732`** and `mspaint.exe` had **PID `29620`** (Thread ID `24108`). These match the output printed by `winprocess.exe` and shown in Task Manager.

5. **Compare the Processes tab (tree view) and the Details tab (PID/PPID columns). Which view makes it easier to understand the parent-child relationship? Why?**

   > The **Processes** tab makes the hierarchy immediately obvious visually by nesting child processes under their parent, whereas the **Details** tab requires matching numeric `PID` and `Parent PID` values across rows—though Details is more precise when verifying exact PIDs.

---

## Task 3: Shared Memory IPC

### Compilation & Execution

Screenshot of compiling and running `shm-producer` and `shm-consumer`:

![Task 3 - Compile & Run](screenshots/task3_compile_run.png)

### Output

```
Consumer: reading from shared memory 'OS-kriya'
Consumer: message = "Hello, this is shared memory IPC!"
Consumer: shared memory unlinked.
```

### Questions

1. **What does `shm_open()` do? How is it different from `open()`?**

   > `shm_open()` creates or opens a POSIX shared memory object (typically backed by `/dev/shm` in memory) and returns a file descriptor. Unlike `open()`, which opens regular files or devices on a filesystem path, `shm_open()` takes a shared memory object name and specifically manages IPC memory objects.

2. **What does `mmap()` do? Why is shared memory faster than other IPC methods?**

   > `mmap()` maps the shared memory object's pages directly into the calling process's virtual address space. Shared memory is the fastest IPC mechanism because once mapped, processes read and write directly to the same physical memory pages without kernel-mediated data copying on every transfer.

3. **Why must the shared memory name match between producer and consumer?**

   > Both processes use the name (e.g., `"OS-kriya"`) to look up the exact same kernel shared memory object. If the names differ, the consumer will either fail to find the object (`ENOENT`) or open a completely different memory region.

4. **What does `shm_unlink()` do? What would happen if the consumer didn't call it?**

   > `shm_unlink()` removes the shared memory object name from the system so it is freed once all processes unmap/close it. Without `shm_unlink()`, the shared memory object persists in `/dev/shm` until manually deleted or the system reboots.

5. **If the consumer runs before the producer, what happens? Try it and describe the error.**

   > Running `./shm-consumer` before `./shm-producer` fails with `shm_open: No such file or directory` (`Hint: Did you run shm-producer first?`) because the consumer opens the shared memory object with `O_RDONLY` (without `O_CREAT`), so it does not exist yet in `/dev/shm`.

---

## Task 4: Message Queue IPC

### Compilation & Execution

Screenshot of compiling and running `sender` and `receiver`:

![Task 4 - Compile & Run](screenshots/task4_compile_run.png)

### Output

```
Receiver: message received from queue '/queue-kriya'
Receiver: message = "Hello from sender! This is message queue IPC."
Receiver: queue unlinked.
```

### Questions

1. **How is a message queue different from shared memory? When would you use one over the other?**

   > A message queue sends discrete, structured messages in FIFO order (or by priority) managed by the kernel, with built-in synchronization. Shared memory provides an unstructured region of memory where processes must synchronize access themselves (e.g., with semaphores). Use shared memory for high-throughput bulk data transfer, and message queues when you want decoupled, discrete message passing with built-in queuing.

2. **Why does the queue name in `common.h` need to start with `/`?**

   > POSIX requires message queue names to begin with a single leading `/` (with no other `/` characters) so they map cleanly into the virtual `/dev/mqueue` namespace across processes.

3. **What does `mq_unlink()` do? What happens if neither the sender nor receiver calls it?**

   > `mq_unlink()` removes the message queue name from the system so the queue is destroyed once all descriptors are closed. If neither calls it, the queue and any unread messages remain in `/dev/mqueue` until removed or rebooted.

4. **What happens if you run the receiver before the sender?**

   > Since `receiver.c` opens the queue with `O_RDONLY` (without `O_CREAT`), `mq_open()` fails with `No such file or directory` if the queue does not exist yet. If the queue already existed and was empty, `mq_receive()` would block until a message arrives.

5. **Can multiple senders send to the same queue? Can multiple receivers read from the same queue?**

   > Yes. Multiple senders can open the same queue and call `mq_send()` concurrently, and multiple receivers can call `mq_receive()` on the same queue—each message is delivered to only one receiver in FIFO/priority order.

---

## Reflection

What did you learn from this activity? What was the most interesting difference between Linux and Windows process creation? Which IPC method do you prefer and why?

> Through this activity, I observed how Linux separates process duplication (`fork()`) from program loading (`exec()`), whereas Windows combines both into `CreateProcess()`. Comparing the two IPC mechanisms, POSIX shared memory provides direct, zero-copy memory access for maximum speed, while POSIX message queues offer cleaner built-in synchronization and structured message passing.
