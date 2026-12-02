"""hello_before.py — Problem 2 simulation WITHOUT semaphores (unpredictable order)."""
import threading
import time


def process1() -> None:
    print("H", end="", flush=True)
    time.sleep(0.01)
    print("E", end="", flush=True)


def process2() -> None:
    print("L", end="", flush=True)
    time.sleep(0.01)
    print("L", end="", flush=True)


def process3() -> None:
    print("O", end="", flush=True)


if __name__ == "__main__":
    t1 = threading.Thread(target=process1)
    t2 = threading.Thread(target=process2)
    t3 = threading.Thread(target=process3)

    t3.start()
    t2.start()
    t1.start()

    t1.join()
    t2.join()
    t3.join()
    print()
