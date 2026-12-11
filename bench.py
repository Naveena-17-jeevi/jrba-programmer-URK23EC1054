
import random
import time

from algorithms import binary_search


def benchmark(n):
    """Compare three search methods using 500 random lookups."""
    numbers = list(range(n))
    numbers_set = set(numbers)

    targets = [random.randint(0, n - 1) for _ in range(500)]

    # Linear membership search
    start = time.perf_counter()

    for target in targets:
        target in numbers

    list_time = time.perf_counter() - start

    # Binary search
    start = time.perf_counter()

    for target in targets:
        binary_search(numbers, target)

    binary_time = time.perf_counter() - start

    # Set membership search
    start = time.perf_counter()

    for target in targets:
        target in numbers_set

    set_time = time.perf_counter() - start

    return list_time, binary_time, set_time


def main():
    """Run benchmarks for different list sizes."""
    print(f"{'n':>10} {'List Search':>15} {'Binary Search':>15} {'Set Search':>15}")

    for n in [1000, 10000, 100000, 1000000]:
        list_time, binary_time, set_time = benchmark(n)

        print(
            f"{n:>10} "
            f"{list_time:>15.6f} "
            f"{binary_time:>15.6f} "
            f"{set_time:>15.6f}"
        )


if __name__ == "__main__":
    main()
