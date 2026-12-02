# Class Activity 6 - Deadlock Simulation

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Programming Language Used:** Java (`java.util.concurrent.Semaphore`, `Thread`)

## How to Run

```bash
# Task 1: Deadlock simulation
javac task1_deadlock/DeadlockSimulation.java
java -cp task1_deadlock DeadlockSimulation

# Task 2: Deadlock prevention with semaphore mutex
javac task2_prevention/DeadlockFixed.java
java -cp task2_prevention DeadlockFixed
```

---

## Task 1: Deadlock Version

![Deadlock version](screenshots/task1_deadlock.png)

- Shared resources: `Account A` (`1000`) and `Account B` (`1000`)
- Transaction 1: `Worker 1` transfers `100` from `Account A` to `Account B`
- Transaction 2: `Worker 2` transfers `200` from `Account B` to `Account A`
- Deadlock message shown: `Deadlock detected: transactions are stuck`
- Explanation of why the program got stuck: `Worker 1` acquired `Account A`'s lock and slept `100 ms`, while `Worker 2` acquired `Account B`'s lock and slept `100 ms`. Afterward, `Worker 1` blocked waiting for `Account B` and `Worker 2` blocked waiting for `Account A`, forming a circular wait where neither thread could proceed.

---

## Task 2: Deadlock Prevention Version

![Deadlock prevention](screenshots/task2_prevention.png)

- Prevention strategy used: Single shared semaphore `mutex` protecting the entire transfer critical section
- Semaphore mutex initial value: `1`
- Starting total: `2000` (`A=1000`, `B=1000`)
- Final total: `2000` (`Final A: 1100`, `Final B: 900`)
- Did both transfers complete? `Yes`
- Why no deadlock occurred: Only one worker can acquire `mutex` and perform a transfer at a time, so there is never a second thread holding one account lock while waiting for another.

---

## Questions

1. **What are the two shared resources in your bank transaction simulation?**
   > `Account A` (starting balance `1000`) and `Account B` (starting balance `1000`), along with their semaphore locks.

2. **Which line or section of your Task 1 program creates hold-and-wait?**
   > `from.lock.acquire();` followed by `Thread.sleep(100);` and `to.lock.acquire();` inside `Transfer.transfer()` creates hold-and-wait: each worker holds its source account's semaphore while waiting to acquire the destination account's semaphore.

3. **How does Task 1 create circular wait?**
   > `Worker 1` locks `Account A` and waits for `Account B`, while simultaneously `Worker 2` locks `Account B` and waits for `Account A` (`Worker 1 -> Account B -> Worker 2 -> Account A`).

4. **Why does the Task 1 program need a watchdog or timeout?**
   > Without a watchdog/timeout (`t1.join(2000); t2.join(2000);`), both deadlocked threads would block forever on `to.lock.acquire()` and the program would hang silently instead of reporting the deadlock and exiting.

5. **How does the single semaphore mutex prevent deadlock in Task 2?**
   > Every transfer acquires the single shared `mutex` (`new Semaphore(1)`) before touching either account and releases it in a `finally` block afterward, serializing transfers so two workers never contend for opposite account locks at the same time.

6. **Which of the four deadlock conditions does your Task 2 solution remove or avoid?**
   > It removes **hold-and-wait** (and therefore **circular wait**) because a worker acquires the single `mutex` representing all transfer resources at once instead of holding one account lock while requesting a second lock.

7. **Why must the final total bank balance remain unchanged after both transfers?**
   > Transfers only move money between `Account A` and `Account B` (`-100/+100` and `-200/+200`), so total money is conserved (`1000 + 1000 = 2000` before, `1100 + 900 = 2000` after). Any change in the total would indicate lost updates or a corrupted/partial transfer.

---

## Reflection

> This activity showed how easily two-lock operations can deadlock when threads acquire locks in opposite orders, and why real banking and database systems must either serialize critical transactions, enforce a strict global lock ordering, or use timeouts and retry/rollback mechanisms to recover from deadlocks.
