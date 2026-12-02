"""hello_after.py — Problem 2 simulation WITH semaphores (always prints HELLO)."""
import threading

start_h = threading.Semaphore(1)
after_e = threading.Semaphore(0)
after_l1 = threading.Semaphore(0)
after_l2 = threading.Semaphore(0)


def process1() -> None:
    start_h.acquire()
    print("H", end="", flush=True)
    print("E", end="", flush=True)
    after_e.release()


def process2() -> None:
    after_e.acquire()
    print("L", end="", flush=True)
    after_l1.release()
    after_l1.acquire()
    print("L", end="", flush=True)
    after_l2.release()


def process3() -> None:
    after_l2.acquire()
    print("O", end="", flush=True)


if __name__ == "__main__":
    t1 = threading.Thread(target=process1)
    t2 = threading.Thread(target=process2)
    t3 = threading.Thread(target=process3)

    # Start in reverse order to prove semaphores enforce HELLO regardless of scheduling
    t3.start()
    t2.start()
    t1.start()

    t1.join()
    t2.join()
    t3.join()
    print()
