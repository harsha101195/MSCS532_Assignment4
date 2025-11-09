import time, random, statistics, csv
from .heapsort import heapsort
from typing import List, Callable, Tuple
import os
from pathlib import Path

def mergesort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:]); merged.extend(right[j:])
    return merged

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return quicksort(less) + equal + quicksort(greater)

def benchmark_sort(fn: Callable[[List[int]], List[int]], sizes: List[int], dist: str, trials: int = 3, seed: int = 123) -> List[Tuple[int, float]]:
    rng = random.Random(seed)
    results = []
    for n in sizes:
        times = []
        for _ in range(trials):
            if dist == "random":
                arr = [rng.randrange(0, 10**6) for _ in range(n)]
            elif dist == "sorted":
                arr = [i for i in range(n)]
            elif dist == "reverse":
                arr = [i for i in range(n, 0, -1)]
            elif dist == "few_unique":
                arr = [rng.randrange(0, 5) for _ in range(n)]
            else:
                arr = [rng.randrange(0, 10**6) for _ in range(n)]
            data = list(arr)
            start = time.perf_counter()
            out = fn(data) if fn is not heapsort else fn(data)
            if fn is heapsort:
                _ = data
            end = time.perf_counter()
            times.append(end - start)
        results.append((n, statistics.mean(times)))
    return results

def main():
    sizes = [1000, 5000, 10000, 20000]
    sorters = {
        "Heapsort": lambda a: heapsort(a),
        "Mergesort": lambda a: mergesort(a),
        "Quicksort": lambda a: quicksort(a),
    }
    dists = ["random", "sorted", "reverse", "few_unique"]
    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = BASE_DIR / "datasets"
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    out_path = DATA_DIR / "sorting_benchmarks.csv"
    with out_path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["distribution", "algorithm", "n", "avg_seconds"])
        for dist in dists:
            for name, fn in sorters.items():
                for n, t in benchmark_sort(fn, sizes, dist=dist, trials=5):
                    writer.writerow([dist, name, n, t])

if __name__ == "__main__":
    main()
