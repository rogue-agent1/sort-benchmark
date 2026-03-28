#!/usr/bin/env python3
"""sort_benchmark - Benchmark multiple sorting algorithms."""
import argparse, json, time, random, sys

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]; j = i - 1
        while j >= 0 and arr[j] > key: arr[j+1] = arr[j]; j -= 1
        arr[j+1] = key
    return arr

def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    left, right = merge_sort(arr[:mid]), merge_sort(arr[mid:])
    result = []; i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]: result.append(left[i]); i += 1
        else: result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

def quicksort(arr):
    if len(arr) <= 1: return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + mid + quicksort(right)

def heap_sort(arr):
    import heapq; return list(heapq.nsmallest(len(arr), arr))

ALGOS = {"insertion": insertion_sort, "merge": merge_sort, "quick": quicksort, "heap": heap_sort, "builtin": sorted}

def bench(algo, arr, runs=3):
    times = []
    for _ in range(runs):
        a = arr[:]
        t0 = time.perf_counter(); algo(a); t1 = time.perf_counter()
        times.append(t1 - t0)
    return min(times)

def main():
    p = argparse.ArgumentParser(description="Sorting benchmark")
    p.add_argument("-n", "--size", type=int, default=10000)
    p.add_argument("-a", "--algorithms", nargs="*", default=list(ALGOS.keys()))
    p.add_argument("-r", "--runs", type=int, default=3)
    p.add_argument("--pattern", choices=["random","sorted","reversed","nearly"], default="random")
    args = p.parse_args()
    sys.setrecursionlimit(max(10000, args.size * 2))
    if args.pattern == "random": arr = [random.randint(0, 10**6) for _ in range(args.size)]
    elif args.pattern == "sorted": arr = list(range(args.size))
    elif args.pattern == "reversed": arr = list(range(args.size, 0, -1))
    else: arr = list(range(args.size)); random.shuffle(arr[:args.size//10])
    print(f"Benchmarking {args.size} elements ({args.pattern}), {args.runs} runs each:\n")
    results = []
    for name in args.algorithms:
        if name not in ALGOS: continue
        if name == "insertion" and args.size > 50000: print(f"  {name:>12s}: SKIP (too slow)"); continue
        t = bench(ALGOS[name], arr, args.runs)
        results.append((name, t))
        print(f"  {name:>12s}: {t*1000:8.2f}ms")
    if results:
        fastest = min(results, key=lambda x: x[1])
        print(f"\nFastest: {fastest[0]} ({fastest[1]*1000:.2f}ms)")

if __name__ == "__main__":
    main()
