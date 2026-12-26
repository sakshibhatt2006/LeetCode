# container-with-most-water0535

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T09:23:34.519Z  

```py
class Solution:
    def maxWater(self, arr):
        left=0
        right=len(arr)-1
        max_area=0
        while left<right:
            width=right-left
            h=min(arr[left],arr[right])
            area=width*h
            max_area=max(max_area,area)
            if arr[left]<arr[right]:
                left+=1
            else:
                right-=1
        return max_area
        # code here

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/container-with-most-water0535/1)