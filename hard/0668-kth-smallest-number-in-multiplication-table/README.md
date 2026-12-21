# Kth Smallest Number in Multiplication Table

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Nearly everyone has used the Multiplication Table. The multiplication table of size `m x n` is an integer matrix `mat` where `mat[i][j] == i * j` (**1-indexed**).

Given three integers `m`, `n`, and `k`, return *the *`kth`* smallest element in the *`m x n`* multiplication table*.

 

Original
Python3
**Example 1:**

```
Input: m = 3, n = 3, k = 5
Output: 3
Explanation: The 5th smallest number is 3.

```

**Example 2:**

```
Input: m = 2, n = 3, k = 6
Output: 6
Explanation: The 6th smallest number is 6.

```

 

**Constraints:**

- 1 <= m, n <= 3 * 104
- 1 <= k <= m * n

## Solution

**Language:** Python  
**Runtime:** 262 ms (beats 89.53%)  
**Memory:** 19.2 MB (beats 63.34%)  
**Submitted:** 2026-12-21T14:07:15.846Z  

```py
class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        if m > n:
            m, n = n, m

        def count(x: int) -> int:
            total = 0
            for i in range(1, m + 1):
                total += min(n, x // i)
            return total

        lo, hi = 1, m * n
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
```

---

[View on LeetCode](https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/)