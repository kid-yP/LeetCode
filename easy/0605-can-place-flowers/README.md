# Can Place Flowers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You have a long flowerbed in which some of the plots are planted, and some are not. However, flowers cannot be planted in **adjacent** plots.

Given an integer array `flowerbed` containing `0`'s and `1`'s, where `0` means empty and `1` means not empty, and an integer `n`, return `true` *if* `n` *new flowers can be planted in the* `flowerbed` *without violating the no-adjacent-flowers rule and* `false` *otherwise*.

 

Original
Python3
**Example 1:**

```
Input: flowerbed = [1,0,0,0,1], n = 1
Output: true

```

**Example 2:**

```
Input: flowerbed = [1,0,0,0,1], n = 2
Output: false

```

 

**Constraints:**

- 1 <= flowerbed.length <= 2 * 104
- flowerbed[i] is 0 or 1.
- There are no two adjacent flowers in flowerbed.
- 0 <= n <= flowerbed.length

## Solution

**Language:** Python  
**Runtime:** 8 ms (beats 64.45%)  
**Memory:** 19.7 MB (beats 23.35%)  
**Submitted:** 2026-12-15T11:13:34.335Z  

```py
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        count = 0
        length = len(flowerbed)

        for i in range(length):
            if flowerbed[i] == 0:
                left_empty = (i == 0) or (flowerbed[i - 1] == 0)
                right_empty = (i == length - 1) or (flowerbed[i + 1] == 0)

                if left_empty and right_empty:
                    flowerbed[i] = 1
                    count += 1
                    if count >= n:
                        return True

        return count >= n
```

---

[View on LeetCode](https://leetcode.com/problems/can-place-flowers/)