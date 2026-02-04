import random
from search_algorithms import *

# Generate test data
def generate_data(n: int) -> list:
    return sorted(random.sample(range(10*n), n))

sizes = [1000, 10000, 100000]
target = 50000

print("Search Algorithm Benchmarks (avg time over 100 runs)\n")
print(f"{'Size':<8} {'Linear':<10} {'Binary':<10} {'Jump':<10} {'Exp':<10}")
print("-" * 45)

for n in sizes:
    arr = generate_data(n)
    times = {
        'Linear': time_search(linear_search, arr[:], target % (10*n)),
        'Binary': time_search(binary_search, arr, target),
        'Jump': time_search(jump_search, arr, target),
        'Exp': time_search(exponential_search, arr, target)
    }
    print(f"{n:<8} {times['Linear']:<10.6f} {times['Binary']:<10.6f} {times['Jump']:<10.6f} {times['Exp']:<10.6f}")

print("\nExample: binary_search([1,3,5,7], 5) -> 2")
