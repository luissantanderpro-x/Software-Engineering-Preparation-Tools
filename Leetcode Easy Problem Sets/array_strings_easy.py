from typing import List

# Table Of Contents
# ========================================================
"""
268. Missing Number
283. Move Zeroes 
"""
# ========================================================

# 268. Missing Number
"""
Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.
Example 1:
Input: nums = [3,0,1]
URL: https://leetcode.com/problems/missing-number/?envType=problem-list-v2&envId=array
"""
# =======================================================================================================
def missing_number(arr: List[int]) -> int:
    found = {len(nums)}
    i = 0
    while i < len(arr):
        if i in found:
            found.remove(i)
        else:
            found.add(i)
        if nums[i] in found:
            found.remove(nums[i])
        else:
            found.add(nums[i])
        i += 1
    return found.pop()
nums = [3,0,1]
print(missing_number(nums))

# 283. Move Zeroes
'''
Given an integer array nums, move all 0's to the end of it while maintaining the relative order of the non-zero elements.
Note that you must do this in-place without making a copy of the array.
Example 1:
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]
Example 2:
Input: nums = [0]
Output: [0]
- Constraints:
- 1 <= nums.length <= 104
- -231 <= nums[i] <= 231 - 1
URL: https://leetcode.com/problems/move-zeroes/?envType=problem-list-v2&envId=array
'''
def move_zeroes(arr: List[int]) -> List[int]:
    p1, p2 = 0, 1
    n = len(arr)
    while p2 < n and p1 != p2:
        if arr[p1] != 0:
            p1 += 1
        else:
            while p2 < n and nums[p2] == 0:
                p2 += 1
            if p2 < n:
                nums[p1], nums[p2] = nums[p2], nums[p1]
            p1 += 1
        p2 += 1
    return arr
# Testing
nums = [0,1,0,3,12]
print(move_zeroes(nums))

# 349. Intersection of Two Arrays
"""
Given two integer arrays nums1 and nums2, return an array of their intersection. Each element in the result must be unique and you may return the result in any order.
Example 1:
Input: nums1 = [1,2,2,1], nums2 = [2,2]
Output: [2]
Example 2:
Input: nums1 = [4,9,5], nums2 = [9,4,9,8,4]
Output: [9,4]
Explanation: [4,9] is also accepted.
URL: https://leetcode.com/problems/intersection-of-two-arrays/submissions/1572026938/?envType=problem-list-v2&envId=array
"""
def intersection(arr1: List[int], arr2: List[int]) -> List[int]:
    s1 = set(arr1)
    s2 = set(arr2)
    return list(s1.intersection(s2))
nums1 = [1,2,2,1]
nums2 = [2,2]
print(intersection(nums1, nums2))