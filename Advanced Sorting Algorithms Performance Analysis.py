import random
import time
import matplotlib.pyplot as plt
import os


# --- Helper Functions to generate and save array---
def generate_and_save_array(n, filename):
    if not os.path.exists(filename):
        print(f"Generating array of size {n}...")
        array = [random.randint(1, n) for _ in range(n)]
        with open(filename, "w") as f:
            f.write(" ".join(map(str, array)))
        print(f"Array saved to {filename}")
    else:
        print(f"File {filename} already exists.")


# --- Helper Functions to load array---
def load_array_from_file(filename):
    with open(filename, "r") as f:
        return list(map(int, f.read().split()))


# ======== Merge Sort ========
def merge_sort(arr):
    comparisons = 0
    moves = 0
    swaps = 0  # Merge sort doesn't do swaps

    def merge(left, right):
        nonlocal comparisons, moves
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if left[i] <= right[j]:
                merged.append(left[i])
                moves += 1
                i += 1
            else:
                merged.append(right[j])
                moves += 1
                j += 1
        while i < len(left):
            merged.append(left[i])
            moves += 1
            i += 1
        while j < len(right):
            merged.append(right[j])
            moves += 1
            j += 1
        return merged

    def divide(lst):
        if len(lst) <= 1:
            return lst
        mid = len(lst) // 2
        left = divide(lst[:mid])
        right = divide(lst[mid:])
        return merge(left, right)

    sorted_arr = divide(arr)
    for i in range(len(arr)):
        arr[i] = sorted_arr[i]
        moves += 1  # copy back to original array

    return comparisons, moves, swaps


# ======== Quick Sort ========
def quick_sort(arr):
    comparisons = 0
    moves = 0
    swaps = 0

    def partition(low, high):
        nonlocal comparisons, moves, swaps
        pivot_index = random.randint(low, high)
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        swaps += 1
        moves += 2

        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            comparisons += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
                moves += 2
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        swaps += 1
        moves += 2
        return i + 1

    def sort(low, high):
        if low < high:
            pi = partition(low, high)
            sort(low, pi - 1)
            sort(pi + 1, high)

    sort(0, len(arr) - 1)
    return comparisons, moves, swaps


# ======== Heap Sort ========
def heap_sort(arr):
    comparisons = 0
    moves = 0
    swaps = 0

    def heapify(n, i):
        nonlocal comparisons, moves, swaps
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n:
            comparisons += 1
            if arr[l] > arr[largest]:
                largest = l
        if r < n:
            comparisons += 1
            if arr[r] > arr[largest]:
                largest = r

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            swaps += 1
            moves += 2
            heapify(n, largest)

    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        swaps += 1
        moves += 2
        heapify(i, 0)

    return comparisons, moves, swaps


# --- Testing Function ---
def run_sorting_test(sort_name, arr):
    arr_copy = arr.copy()
    start_time = time.perf_counter()
    if sort_name == "Merge Sort":
        comparisons, moves, swaps = merge_sort(arr_copy)
    elif sort_name == "Quick Sort":
        comparisons, moves, swaps = quick_sort(arr_copy)
    elif sort_name == "Heap Sort":
        comparisons, moves, swaps = heap_sort(arr_copy)
    end_time = time.perf_counter()
    exec_time = end_time - start_time
    print(
        f"{sort_name}: {exec_time:.4f}s, Comparisons: {comparisons}, Moves: {moves}, Swaps: {swaps}"
    )
    return exec_time, comparisons, moves, swaps


# --- Main Execution ---
if __name__ == "__main__":
    sizes = [10**3, 10**5, 10**7, 10**8]
    algorithms = ["Merge Sort", "Quick Sort", "Heap Sort"]
    results = {
        name: {"times": [], "comparisons": [], "moves": [], "swaps": []}
        for name in algorithms
    }

    for n in sizes:
        filename = f"input_{n}.txt"
        generate_and_save_array(n, filename)

    for n in sizes:
        print(f"\n--- Testing with n = {n:,} ---")
        arr = load_array_from_file(f"input_{n}.txt")
        for alg in algorithms:
            times, comparisons, moves, swaps = run_sorting_test(alg, arr)
            results[alg]["times"].append(times)
            results[alg]["comparisons"].append(comparisons)
            results[alg]["moves"].append(moves)
            results[alg]["swaps"].append(swaps)

    # --- Plot Performance Graph ---
    plt.figure(figsize=(10, 6))
    for alg in algorithms:
        plt.plot(sizes, results[alg]["times"], marker="o", label=alg)
    plt.xlabel("Array Size (n)")
    plt.ylabel("Execution Time (s)")
    plt.title("Sorting Algorithm Performance Comparison")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.xscale("log")
    plt.tight_layout()
    plt.show()
