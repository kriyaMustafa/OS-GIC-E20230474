"""particles_before.py — Problem 1 simulation WITHOUT semaphores (intentionally unsafe)."""
import threading
import time

MAX_PARTICLES = 100  # 50 pairs
NUM_PRODUCERS = 3

buffer = []
produced_pairs = 0
packaged_pairs = 0
stop_event = threading.Event()


def same_pair(p1: str, p2: str) -> bool:
    """Return True if p1 and p2 are P1 and P2 of the same machine and pair ID."""
    return p1.endswith("-P1") and p2.endswith("-P2") and p1.rsplit("-", 1)[0] == p2.rsplit("-", 1)[0]


def producer(machine_id: int) -> None:
    global produced_pairs
    pair_id = 1
    while not stop_event.is_set():
        p1 = f"M{machine_id}-{pair_id}-P1"
        p2 = f"M{machine_id}-{pair_id}-P2"

        if len(buffer) + 2 > MAX_PARTICLES:
            print("The producing machine is broken")
            stop_event.set()
            break

        # Unsafe: no semaphore or mutex between appending P1 and P2
        buffer.append(p1)
        time.sleep(0.005)
        buffer.append(p2)
        produced_pairs += 1
        pair_id += 1
        print(f"Produced pairs: {produced_pairs} | Packaged pairs: {packaged_pairs} | Buffer particles: {len(buffer)}")
        time.sleep(0.02)


def consumer() -> None:
    global packaged_pairs
    while not stop_event.is_set():
        if len(buffer) < 2:
            print("The packaging machine is broken")
            stop_event.set()
            break

        p1 = buffer.pop(0)
        p2 = buffer.pop(0)
        if not same_pair(p1, p2):
            print(f"Pairs are incorrect ({p1} + {p2})")
            print("Pairs are incorrect")
            stop_event.set()
            break

        packaged_pairs += 1
        print(f"Packaged: {p1} + {p2} | Produced pairs: {produced_pairs} | Packaged pairs: {packaged_pairs} | Buffer particles: {len(buffer)}")
        time.sleep(0.03)


if __name__ == "__main__":
    threads = [threading.Thread(target=producer, args=(m,), daemon=True) for m in range(1, NUM_PRODUCERS + 1)]
    threads.append(threading.Thread(target=consumer, daemon=True))
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=5)
