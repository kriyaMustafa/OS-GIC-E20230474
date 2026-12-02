"""particles_after.py — Problem 1 simulation WITH semaphores (safe producer/consumer)."""
import threading
import time

MAX_PAIRS = 50
MAX_PARTICLES = MAX_PAIRS * 2  # 100 particles
NUM_PRODUCERS = 3

buffer = []
produced_pairs = 0
packaged_pairs = 0
stop_event = threading.Event()

empty_pairs = threading.Semaphore(MAX_PAIRS)  # 50 pair slots available
full_pairs = threading.Semaphore(0)           # 0 completed pairs initially
mutex = threading.Semaphore(1)                # protects buffer & counters


def same_pair(p1: str, p2: str) -> bool:
    """Return True if p1 and p2 are P1 and P2 of the same machine and pair ID."""
    return p1.endswith("-P1") and p2.endswith("-P2") and p1.rsplit("-", 1)[0] == p2.rsplit("-", 1)[0]


def producer(machine_id: int) -> None:
    global produced_pairs
    pair_id = 1
    while not stop_event.is_set():
        p1 = f"M{machine_id}-{pair_id}-P1"
        p2 = f"M{machine_id}-{pair_id}-P2"

        if not empty_pairs.acquire(timeout=0.5):
            continue

        mutex.acquire()
        try:
            if stop_event.is_set():
                break
            if len(buffer) + 2 > MAX_PARTICLES:
                print("The producing machine is broken")
                stop_event.set()
                break
            buffer.append(p1)
            buffer.append(p2)
            produced_pairs += 1
            pair_id += 1
            print(f"Produced pairs: {produced_pairs} | Packaged pairs: {packaged_pairs} | Buffer particles: {len(buffer)}")
        finally:
            mutex.release()

        full_pairs.release()
        time.sleep(0.08)


def consumer() -> None:
    global packaged_pairs
    while not stop_event.is_set():
        if not full_pairs.acquire(timeout=0.5):
            continue

        mutex.acquire()
        try:
            if stop_event.is_set():
                break
            if len(buffer) < 2:
                print("The packaging machine is broken")
                stop_event.set()
                break
            p1 = buffer.pop(0)
            p2 = buffer.pop(0)
            if not same_pair(p1, p2):
                print("Pairs are incorrect")
                stop_event.set()
                break
            packaged_pairs += 1
            print(f"Produced pairs: {produced_pairs} | Packaged pairs: {packaged_pairs} | Buffer particles: {len(buffer)} | Packaged: {p1} + {p2}")
        finally:
            mutex.release()

        empty_pairs.release()
        time.sleep(0.10)


if __name__ == "__main__":
    threads = [threading.Thread(target=producer, args=(m,), daemon=True) for m in range(1, NUM_PRODUCERS + 1)]
    threads.append(threading.Thread(target=consumer, daemon=True))
    for t in threads:
        t.start()
    try:
        while not stop_event.is_set():
            time.sleep(0.2)
    except KeyboardInterrupt:
        stop_event.set()
        print("\nStopped by user.")
