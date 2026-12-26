# Maximum Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, find the subarray with the largest sum, and return *its sum*.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.

```

 **Example 2:** 

```
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.

```

 **Example 3:** 

```
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.

```

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

 

 **Follow up:** If you have figured out the `O(n)` solution, try coding another solution using the **divide and conquer** approach, which is more subtle.

## Solution

**Language:** Python  
**Runtime:** 47 ms (beats 19.56%)  
**Memory:** 31.2 MB (beats 54.16%)  
**Submitted:** 2026-12-26T08:37:24.030Z  

```py
class Solution(object):
    def maxSubArray(self, nums):

        curr_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):

            curr_sum = max(nums[i], curr_sum + nums[i])

            max_sum = max(max_sum, curr_sum)

        return max_sum
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-subarray/)