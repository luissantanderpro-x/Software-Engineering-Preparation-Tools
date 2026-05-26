from typing import List
import collections
from math import gcd
"""
88. Merge Sorted Array 
https://leetcode.com/problems/merge-sorted-array/description/?envType=study-plan-v2&envId=top-interview-150
"""
def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    """
    Do not return anything, modify nums1 in-place instead.
    """
    p1, p2, write_index = m - 1, n - 1, m + n - 1

    while p2 >= 0:
        if p1 >= 0 and nums1[p1] > nums2[p2]:
            nums1[write_index] = nums1[p1]
            p1 -= 1
        else:
            nums1[write_index] = nums2[p2]
            nums2[p2] = 0
            p2 -= 1
        write_index -= 1

# Testing
# =================================
# nums1 = [1, 2, 3, 0, 0, 0]
# nums2 = [2,5,6]
# m = 3
# n = 3
# merge(nums1, m, nums2, n)
# print(nums1)
# print(nums2)
# =================================

def removeElement(nums: List[int], val: int) -> int:
    t1, p1, n = 0, 0, len(nums)
    while p1 < n:
        if nums[p1] != val:
            nums[t1] = nums[p1]
            t1 = t1 + 1
        p1 = p1 + 1
    return t1

nums = [3,2,3,5,3,2,3,3]
val = 3

"""
26. Remove Duplicates from Sorted Array

Legend: 
====
wi = write index 
p1 = forward pointer 
"""

def removeDuplicates(nums: List[int]) -> int:
    write_head, read_head, n = 0, 1, len(nums)
    while read_head < n:
        if nums[write_head] != nums[read_head]:
            nums[write_head + 1] = nums[read_head]
            write_head = write_head + 1
        read_head = read_head + 1
    return write_head + 1


nums = [1,1,2,2,3,3,5,5,5,5]

# 28. Remove Duplicates From Sorted Array II
# https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

def removeDuplicates2(nums: List[int]) -> int:
    write_head, read_head, n = 0, 1, len(nums)
    duplicate = False
    while read_head < n:
        while read_head < n and nums[write_head] == nums[read_head]:
            if not duplicate and nums[write_head] == nums[read_head]:
                write_head = write_head + 1
                nums[write_head] = nums[read_head]
                duplicate = True
            read_head = read_head + 1
        if write_head + 1 < n and read_head < n:
            nums[write_head + 1] = nums[read_head]
            write_head = write_head + 1
            duplicate = False
        read_head = read_head + 1
    return  write_head + 1
nums = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,3,3,3,3,3,3,3,3,3,3,3,3,3,4]

# ========================================================================================
#169. Majority Element
def majorityElement(nums: List[int]) -> int:
    values = {}
    majority_element = nums[0]
    values[majority_element] = 0
    for num in nums:
        values[num] = values.get(num, 0) + 1
        if values.get(num) > values.get(majority_element):
            majority_element = num
    return majority_element

# Testing
# =================
test1 = [3,2,3]

# ========================================================================================
#169. Rotate Array
# Given an integer array nums, rotate the array to the right by k steps, where k is non-negative.

# Time: O(n2)
# Space: O(1)
def rotate_slow(nums: List[int], k: int) -> None:
    while k > 0:
        i = len(nums) - 2
        while i >= 0:
            nums[i], nums[i+1] = nums[i+1], nums[i]
            i -= 1
        k = k - 1

def rotate(arr: List[int], k: int) -> None:
    k = -k
    n = len(arr)
    k %= n
    for i in range(gcd(k, n)):
        temp = arr[i]
        j = i
        while True:
            nj = (j + k) % n
            if nj == i:
                break
            arr[j] = arr[nj]
            j = nj
        arr[j] = temp

def shift_left(arr, k):
    k = -k
    n = len(arr)
    k %= n

    # reverse [0..k-1]
    l, r = 0, k - 1
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1; r -= 1

    # reverse [k..n-1]
    l, r = k, n - 1
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1; r -= 1

    # reverse [0..n-1]
    l, r = 0, n - 1
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1; r -= 1
# Testing
# =================
test2 = [1,2,3,4,5] # 6 7
shift_left(test2, 2)
print(test2)
# =======================================================================================================
# 121. Best Time To Buy and Sell Stock

def max_profit_brute_force(prices: List[int]) -> int:
    p1, p2 = 0, 1
    n = len(prices)
    max_sale = 0
    while p1 < n:
        while p2 < n:
            profit = prices[p2] - prices[p1]
            if profit > 0 and profit > max_sale:
                max_sale = profit
            p2 = p2 + 1
        p1 = p1 + 1
        p2 = p1 + 1

    return max_sale

def max_profit(prices: List[int]) -> int:
    p1, p2, n = 0, 1, len(prices)
    max_sale = 0
    while p2 < n:
        profit = prices[p2] - prices[p1]
        if prices[p2] < prices[p1]:
            p1 = p2
            p2 = p1 + 1
            continue
        elif profit > 0 and profit > max_sale:
            max_sale = profit
        p2 = p2 + 1
    return max_sale

# Testing
# =================
# print(max_profit([7,6,5,8,3,1]))
# print(max_profit([7,1,5,3,6,4]))
# =======================================================================================================

# 122. Best Time to Buy & Sell Stock II

def max_profit_2(prices: List[int]) -> int:
    p1, p2 = 0, 1
    n = len(prices)
    max_sale = 0
    while p2 < n:
        profit = prices[p2] - prices[p1]
        if prices[p2] < prices[p1]:
            p1 = p2
            p2 = p1 + 1
            continue
        elif profit > 0:
            max_sale = max_sale + profit
            p1 = p2
        p2 = p2 + 1
    return max_sale

# print(max_profit_2([7,1,5,3,6,4]))
# print(max_profit_2([1,2,3,4,5,]))
# print(max_profit_2([7,6,4,3,1]))
# ======================================================================================

# 55. Jump Game
def can_jump1_not_correct(arr: List[int]) -> bool:
    n = len(arr)
    p1, p2 = 0, 1
    if n == 1:
        return True
    while p1 < n and arr[p1] != 0:
        max_jumps = arr[p1] + p2
        if max_jumps >= n:
            return True
        while p2 < max_jumps:
            if arr[p2] > max_jumps - p2 and arr[p2] > p1:
                p1 = p2
                break
            p2 = p2 + 1
        if p2 == max_jumps:
            p1 = p2 - 1
        p2 = p1 + 1
    return False

def can_jump(arr: List[int]) -> bool:
    p1, max_reach, n = 0, 0, len(arr)
    if n == 1:
        return True
    while p1 < n and p1 <= max_reach:
        if max_reach >= n - 1:
            return True
        if p1 + arr[p1] > max_reach:
            max_reach = p1 + arr[p1]
        p1 = p1 + 1
    return False

print(can_jump([1,1,2,2,0,1,1]))
print(can_jump([2,3,1,1,4]))

