# Subarrays with K Distinct Integers

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array **arr[]** of positive integers and an integer **k**, find the number of subarrays in **arr[]** where the count of distinct integers is exactly **k.** 

 **Examples:** 

```
Input: arr[] = [1, 2, 2, 3], k = 2
Output: 4
Explanation: Subarrays formed with exactly 2 different integers are: arr[0..1], arr[0..2], arr[1..3] and arr[2..3].
``` ```
Input: arr[] = [3, 1, 2, 2, 3], k = 3
Output: 4
Explanation: Subarrays formed with exactly 3 distinct integers are: arr[0..2], arr[0..3], arr[0..4], arr[1..4].
``` ```
Input: arr[] = [1, 1, 1, 1], k = 2
Output: 0
Explanation: There is no subarray having exactly 2 distinct integers.
```

## Solution

**Language:** Python  
**Runtime:** 2.16 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T18:04:32.825Z  

```py
class Solution:
    def exactlyK(self, arr: list[int], k: int) -> int:
                def atMost(k):

                    left = 0
                    count = 0
                    freq = {}

                    for right in range(len(arr)):

                        freq[arr[right]] = freq.get(arr[right], 0) + 1

                        while len(freq) > k:

                            freq[arr[left]] -= 1

                            if freq[arr[left]] == 0:
                                del freq[arr[left]]

                            left += 1

                        count += right - left + 1

                    return count

                return atMost(k) - atMost(k - 1)
        # Code here

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/subarrays-with-k-different-integers/1)