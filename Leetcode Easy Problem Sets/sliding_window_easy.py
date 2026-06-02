from typing import List


# 219. Contains Duplicate II

# Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.

def containsNearbyDuplicate(nums: list[int], k: int) -> bool:
    left = 0
    d = {}
    n = len(nums)
    for right in range(n):
        while right-left > k:
            del d[nums[left]]
            left += 1
        if nums[right] in d:
            return True
        d[nums[right]] = 1
    return False

res = containsNearbyDuplicate([1,2,3,1],3)
print(res)

# 594. Longest Harmonious Subsequence

# URL: https://www.youtube.com/watch?v=4pdlRD8kE8A

def findLHS(nums: List[int]) -> int:
    nums.sort()
    left = 0
    best = 0
    for right in range(len(nums)):
        while nums[right] - nums[left] > 1:
            left += 1
        if nums[right] - nums[left] == 1:
            best = max(best, right - left + 1)
    return best


print(findLHS([1,3,2,2,5,2,3,7]))