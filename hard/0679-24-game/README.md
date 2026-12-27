# 24 Game

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

You are given an integer array `cards` of length `4`. You have four cards, each containing a number in the range `[1, 9]`. You should arrange the numbers on these cards in a mathematical expression using the operators `['+', '-', '*', '/']` and the parentheses `'('` and `')'` to get the value 24.

You are restricted with the following rules:

- The division operator '/' represents real division, not integer division. For example, 4 / (1 - 2 / 3) = 4 / (1 / 3) = 12.
- Every operation done is between two numbers. In particular, we cannot use '-' as a unary operator. For example, if cards = [1, 1, 1, 1], the expression "-1 - 1 - 1 - 1" is not allowed.
- You cannot concatenate numbers together For example, if cards = [1, 2, 1, 2], the expression "12 + 12" is not valid.

Return `true` if you can get such expression that evaluates to `24`, and `false` otherwise.

 

Original
Python3
**Example 1:**

```
Input: cards = [4,1,8,7]
Output: true
Explanation: (8-4) * (7-1) = 24

```

**Example 2:**

```
Input: cards = [1,2,1,2]
Output: false

```

 

**Constraints:**

- cards.length == 4
- 1 <= cards[i] <= 9

## Solution

**Language:** Python  
**Runtime:** 15 ms (beats 97.45%)  
**Memory:** 19.4 MB (beats 47.59%)  
**Submitted:** 2026-12-27T18:26:06.788Z  

```py
class Solution:
    def judgePoint24(self, cards: List[int]) -> bool:
        def dfs(nums):
            if len(nums) == 1:
                return abs(nums[0] - 24) < 1e-6

            for i in range(len(nums)):
                for j in range(i + 1, len(nums)):
                    rest = [nums[k] for k in range(len(nums)) if k != i and k != j]
                    a, b = nums[i], nums[j]

                    candidates = [a + b, a - b, b - a, a * b]
                    if abs(b) > 1e-12:
                        candidates.append(a / b)
                    if abs(a) > 1e-12:
                        candidates.append(b / a)

                    for x in candidates:
                        rest.append(x)
                        if dfs(rest):
                            return True
                        rest.pop()

            return False

        return dfs([float(x) for x in cards])
```

---

[View on LeetCode](https://leetcode.com/problems/24-game/)