#!/usr/bin/env python3
"""
recursion_practice.py
Original practice exercises — MIT 6.100L, Recursion & Algorithmic Complexity

Not a course problem-set solution. Written independently to exercise:
base cases, recursive correctness, recursion vs. iteration, and memoization.

Run directly: python3 recursion_practice.py
"""


def factorial(n: int) -> int:
    """n! via simple recursion. O(n) time, O(n) call-stack space."""
    if n < 0:
        raise ValueError("factorial undefined for negative numbers")
    if n == 0:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case


def factorial_iterative(n: int) -> int:
    """Same result as factorial(), O(1) space — no call stack growth."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci_naive(n: int) -> int:
    """Textbook recursive Fibonacci. O(2^n) time — exponential, deliberately slow."""
    if n <= 1:
        return n
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


def fibonacci_memo(n: int, memo: dict = None) -> int:
    """Same result, memoized. O(n) time, O(n) space — each subproblem solved once."""
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


def recursive_binary_search(sorted_list: list, target, lo: int = 0, hi: int = None) -> bool:
    """O(log n) search on a sorted list. Demonstrates divide-and-conquer recursion."""
    if hi is None:
        hi = len(sorted_list) - 1
    if lo > hi:
        return False                            # base case: search space exhausted
    mid = (lo + hi) // 2
    if sorted_list[mid] == target:
        return True
    elif sorted_list[mid] < target:
        return recursive_binary_search(sorted_list, target, mid + 1, hi)
    else:
        return recursive_binary_search(sorted_list, target, lo, mid - 1)


def count_paths(grid_rows: int, grid_cols: int) -> int:
    """
    Classic recursive combinatorics check: number of distinct paths from
    top-left to bottom-right of a grid_rows x grid_cols grid, moving only
    right or down. Demonstrates recursion with two recursive calls (tree
    recursion, like Fibonacci) rather than one (linear recursion).
    """
    if grid_rows == 1 or grid_cols == 1:
        return 1                                           # only one path along an edge
    return count_paths(grid_rows - 1, grid_cols) + count_paths(grid_rows, grid_cols - 1)


def _self_test():
    """Lightweight checks — not a formal test suite, just sanity checks."""
    assert factorial(5) == 120 == factorial_iterative(5)
    assert factorial(0) == 1

    assert fibonacci_naive(10) == fibonacci_memo(10) == 55

    data = sorted([7, 2, 9, 1, 5, 3, 8])
    assert recursive_binary_search(data, 5) is True
    assert recursive_binary_search(data, 100) is False

    assert count_paths(2, 2) == 2       # right-down or down-right
    assert count_paths(3, 3) == 6

    print("All self-tests passed.")

    # Timing comparison: naive vs memoized Fibonacci grows apart quickly past n=25-30
    import time
    n = 28
    t0 = time.perf_counter()
    fibonacci_naive(n)
    naive_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    fibonacci_memo(n)
    memo_time = time.perf_counter() - t0

    print(f"fibonacci_naive({n}): {naive_time:.4f}s")
    print(f"fibonacci_memo({n}):  {memo_time:.6f}s")
    print(f"Memoization was ~{naive_time / max(memo_time, 1e-9):.0f}x faster at n={n}")


if __name__ == "__main__":
    _self_test()
