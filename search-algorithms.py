import time
import math
from typing import List

def linear_search(arr: List[int], target: int) -> int:
    """O(n) - Scans sequentially."""
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr: List[int], target: int) -> int:
    """O(log n) - Sorted array required."""
    if not arr:
        return -1
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def jump_search(arr: List[int], target: int) -> int:
    """O(sqrt(n)) - Jumps blocks."""
    n = len(arr)
    if n == 0:
        return -1
    step = int(math.sqrt(n))
    prev = 0
    while prev < n and arr[prev] < target:
        prev += step
    start = max(0, prev - step)
    end = min(n, prev + step)
    for i in range(start, end):
        if arr[i] == target:
            return i
    return -1

def exponential_search(arr: List[int], target: int) -> int:
    """O(log n) - Bounds exponentially."""
    if arr[0] == target:
        return 0
    n = len(arr)
    i = 1
    while i < n and arr[i] <= target:
        i *= 2
    return binary_search(arr[i//2:i], target) + i//2 if i < n else -1

def time_search(func, arr, target, runs=100):
    """Benchmark."""
    start = time.time()
    for _ in range(runs):
        func(arr, target)
    return (time.time() - start) / runs
