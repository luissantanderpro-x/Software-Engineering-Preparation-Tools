from typing import List
import collections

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

# 1476. Subrectangle Queries
"""
Implement the class SubrectangleQueries which receives a rows x cols rectangle as a matrix of integers in the constructor and supports two methods:

1. updateSubrectangle(int row1, int col1, int row2, int col2, int newValue)

Updates all values with newValue in the subrectangle whose upper left coordinate is (row1,col1) and bottom right coordinate is (row2,col2).
2. getValue(int row, int col)

Returns the current value of the coordinate (row,col) from the rectangle.
Example 1:
Input
["SubrectangleQueries","getValue","updateSubrectangle","getValue","getValue","updateSubrectangle","getValue","getValue"]
[[[[1,2,1],[4,3,4],[3,2,1],[1,1,1]]],[0,2],[0,0,3,2,5],[0,2],[3,1],[3,0,3,2,10],[3,1],[0,2]]
Output
[null,1,null,5,5,null,10,5]
Explanation
SubrectangleQueries subrectangleQueries = new SubrectangleQueries([[1,2,1],[4,3,4],[3,2,1],[1,1,1]]);  
// The initial rectangle (4x3) looks like:
// 1 2 1
// 4 3 4
// 3 2 1
// 1 1 1
subrectangleQueries.getValue(0, 2); // return 1
subrectangleQueries.updateSubrectangle(0, 0, 3, 2, 5);
// After this update the rectangle looks like:
// 5 5 5
// 5 5 5
// 5 5 5
// 5 5 5 
subrectangleQueries.getValue(0, 2); // return 5
subrectangleQueries.getValue(3, 1); // return 5
subrectangleQueries.updateSubrectangle(3, 0, 3, 2, 10);
// After this update the rectangle looks like:
// 5   5   5
// 5   5   5
// 5   5   5
// 10  10  10 
subrectangleQueries.getValue(3, 1); // return 10
subrectangleQueries.getValue(0, 2); // return 5
Example 2:
Input
["SubrectangleQueries","getValue","updateSubrectangle","getValue","getValue","updateSubrectangle","getValue"]
[[[[1,1,1],[2,2,2],[3,3,3]]],[0,0],[0,0,2,2,100],[0,0],[2,2],[1,1,2,2,20],[2,2]]
Output
[null,1,null,100,100,null,20]
Explanation
SubrectangleQueries subrectangleQueries = new SubrectangleQueries([[1,1,1],[2,2,2],[3,3,3]]);
subrectangleQueries.getValue(0, 0); // return 1
subrectangleQueries.updateSubrectangle(0, 0, 2, 2, 100);
subrectangleQueries.getValue(0, 0); // return 100
subrectangleQueries.getValue(2, 2); // return 100
subrectangleQueries.updateSubrectangle(1, 1, 2, 2, 20);
subrectangleQueries.getValue(2, 2); // return 20
URL: https://leetcode.com/problems/subrectangle-queries/description/
"""
class SubrectangleQueries:
    def __init__(self, rectangle: List[List[int]]):
        self.__rectangle = rectangle

    # Memory Efficiency
    def __iterate_subarray(self, row1, row2):
        for row in range(row1, row2 + 1):
            yield self.__rectangle[row]

    def print_rectangle(self):
        print(self.__rectangle)

    def update_subrectangle(self, row1: int, col1: int, row2: int, col2: int, newValue: int) -> None:
        for row_subarray in self.__iterate_subarray(row1, row2):
            for i in range(col1, col2 + 1):
                row_subarray[i] = newValue

    def get_value(self, row: int, col: int) -> int:
        value = -1
        if 0 <= row < len(self.__rectangle):
            if 0 <= col < len(self.__rectangle[row]):
                value = self.__rectangle[row][col]
        return value

query_commands = ["SubrectangleQueries","getValue","updateSubrectangle","getValue","getValue","updateSubrectangle","getValue","getValue"]
query_chain_values = [[[1,2,1],[4,3,4],[3,2,1],[1,1,1]],[0,2],[0,0,3,2,5],[0,2],[3,1],[3,0,3,2,10],[3,1],[0,2]]

rect = None

# for i in range(len(query_commands)):
#     command = query_commands[i]
#
#     if command == 'SubrectangleQueries':
#         rect = SubrectangleQueries(query_chain_values[i])
#     elif command == 'getValue':
#         rect_value = rect.getValue(query_chain_values[i][0], query_chain_values[i][1])
#         print(rect_value)
#     elif command == 'updateSubrectangle':
#         (row1, col1, row2, col2, new_value) = query_chain_values[i]
#         rect.update_subrectangle(row1, col1, row2, col2, new_value)
#         rect.print_rectangle()

# 1282. Group the People Given the Group Size They Belong To
"""
- There are n people that are split into some unknown number of groups. Each person is labeled with a unique ID from 0 to n - 1.

You are given an integer array groupSizes, where groupSizes[i] is the size of the group that person i is in. For example, if groupSizes[1] = 3, then person 1 must be in a group of size 3.

Return a list of groups such that each person i is in a group of size groupSizes[i].

Each person should appear in exactly one group, and every person must be in a group. If there are multiple answers, return any of them. It is guaranteed that there will be at least one valid solution for the given input.

Example 1:

Input: groupSizes = [3,3,3,3,3,1,3]
Output: [[5],[0,1,2],[3,4,6]]
Explanation: 
- The first group is [5]. The size is 1, and groupSizes[5] = 1.
- The second group is [0,1,2]. The size is 3, and groupSizes[0] = groupSizes[1] = groupSizes[2] = 3.
- The third group is [3,4,6]. The size is 3, and groupSizes[3] = groupSizes[4] = groupSizes[6] = 3.
- Other possible solutions are [[2,1,6],[5],[0,4,3]] and [[5],[0,6,2],[4,3,1]].
Example 2:

Input: groupSizes = [2,1,3,3,3,2]
Output: [[1],[0,5],[2,3,4]]

URL: https://leetcode.com/problems/group-the-people-given-the-group-size-they-belong-to/description/
"""
def group_the_people(groupies: List[int]) -> List[int]:
    res = []
    groups = {}
    for i, size in enumerate(groupies):
        if size not in groups:
            groups[size] = [i]
        else:
            groups[size].append(i)
    for key, value in groups.items():
        if len(value) > key:
            for i in range(0, len(value), key):
                res.append(value[i:i+key])
        else:
            res.append(value)
    res.sort(key=len)
    return res
print(group_the_people([3,3,3,3,3,1,3]))

# 49. Group Anagrams
"""
Given an array of strings strs, group the anagrams together. You can return the answer in any order.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.
Example 1:
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
Example 2:
Input: strs = [""]
Output: [[""]]
Example 3:
Input: strs = ["a"]
Output: [["a"]]
Constraints:

- 1 <= strs.length <= 104
- 0 <= strs[i].length <= 100
- strs[i] consists of lowercase English letters.

NOTES: 
groupings = collections.defaultdict(list) 
This initializes groupings as a dictionary where each key maps to a list.
If a key doesn’t exist, it automatically creates an empty list.
#### Final Dictionary looks like this 
{
    "aet": ["eat", "tea", "ate"],
    "ant": ["tan", "nat"],
    "abt": ["bat"]
}

We process each word like this:

Original String	Sorted Version (sorted(string))	Used as Dictionary Key	Stored in Dictionary
- "eat"	['a', 'e', 't'] → "aet"	"aet"	{"aet": ["eat"]}
- "tea"	['a', 'e', 't'] → "aet"	"aet"	{"aet": ["eat", "tea"]}
- "tan"	['a', 'n', 't'] → "ant"	"ant"	{"aet": ["eat", "tea"], "ant": ["tan"]}
- "ate"	['a', 'e', 't'] → "aet"	"aet"	{"aet": ["eat", "tea", "ate"], "ant": ["tan"]}
- "nat"	['a', 'n', 't'] → "ant"	"ant"	{"aet": ["eat", "tea", "ate"], "ant": ["tan", - "nat"]}
- "bat"	['a', 'b', 't'] → "abt"	"abt"	{"aet": ["eat", "tea", "ate"], "ant": ["tan", - "nat"], "abt": ["bat"]}

URL: https://leetcode.com/problems/group-anagrams/
"""
# =======================================================================================================
def group_anagrams(strs: List[str]) -> List[str]:
    group_dic = {}
    groupings = []
    i = 0
    for word in strs:
        char_array = list(word)
        char_array.sort()
        anagram = ''.join(char_array)
        if anagram not in group_dic:
            group_dic[anagram] = i
            groupings.append([word])
            i = i + 1
        else:
            index = group_dic[anagram]
            groupings[index].append(word)
    return groupings

def hash_string(string: str) -> int:
    prime = 31
    hash_value = 0
    for c in string:
        hash_value += (hash_value * ord(c) + prime) % 2 ** 32
    return hash_value

def group_anagrams_optimized(strs: List[str]) -> list[list[str]]:
    groupings = collections.defaultdict(list)
    for string in strs:
        sorted_string = sorted(string)
        sorted_word = ''.join(sorted_string)
        groupings[sorted_word].append(string)
    print(groupings)
    return [values for values in groupings.values()]

strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
strs2 = ["cab", "tin", "pew", "duh", "may", "ill", "buy", "bar", "max", "doc"]

out = group_anagrams_optimized(strs1)
out2 = group_anagrams(strs2)

# These are anagrams but since they are different words they have different values.
# print(hash_string('eat'))
# print(hash_string('ate'))

# These are different words with same chars but different len but a collision was detected same hash value.
same_chars_different_len = ["aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"]

# for word in same_chars_different_len:
#     print(hash_string(word))
# print(out)
# print(out2)

# =======================================================================================================
# 3. Longest Substring Without Repeating Characters
"""
Given a string s, find the length of the longest substring without repeating characters.

#### Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The
answer is "abc",
with the length of 3.
#### Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The
answer is "b",
with the length of 1.
#### Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The
answer is "wke",
with the length of 3.
Notice
that
the
answer
must
be
a
substring, "pwke" is a
subsequence and not a
substring.

#### Constraints:

0 <= s.length <= 5 * 104
s
consists
of
English
letters, digits, symbols and spaces.
"""
# =======================================================================================================
def length_of_longest_substring(s: str) -> int:
    n = len(s)
    max_length = 0
    for i in range(n):
        for j in range(i, n):
            substring = s[i:j + 1]  # Extract substring
            if len(set(substring)) == len(substring):  # Check uniqueness
                max_length = max(max_length, len(substring))
    return max_length

# Optimal Solution which I did
def lengthOfLongestSubstring(s: str) -> int:
    if s == "": return 0
    p1 = 0
    p2 = p1 + 1
    max_substring_count = 1
    check_repeat = {s[0]}
    n = len(s)
    while p2 < n:
        if s[p2] not in check_repeat:
            check_repeat.add(s[p2])
            p2 = p2 + 1
        else:
            check_repeat.remove(s[p1])
            p1 = p1 + 1
        if p2 - p1 > max_substring_count:
            max_substring_count = p2 - p1
    return max_substring_count

# =======================================================================================================
# 414. Third Maximum Number
"""
Given an integer array nums, return the third distinct maximum number in this array. 
If the third maximum does not exist, return the maximum number.

Input: nums = [3,2,1]
Output: 1
Explanation:
The first distinct maximum is 3.
The second distinct maximum is 2.
The third distinct maximum is 1.
"""
def third_max_brute_force(nums: List[int]) -> int:
    s = {nums[0]}
    p1 = 1
    while p1 < len(nums):
        s.add(nums[p1])
        p1 = p1 + 1
    count = 3
    while len(s) > count:
        s.remove(min(s))
    if len(s) > 2:
        return min(s)
    else:
        return max(s)

def third_max(nums: List[int]) -> int:
    s = {nums[0]}
    p1, count = 1, 1
    while p1 < len(nums):
        if nums[p1] not in s:
            count = count + 1
            s.add(nums[p1])
        if count > 3:
            s.remove(min(s))
            count = count - 1
        p1 = p1 + 1
    if len(s) > 2:
        return min(s)
    else:
        return max(s)

# print(third_max([1,1,2]))
# print(third_max([1,2,2,5,3,5]))
# =======================================================================================================

# 168. Excel Sheet Column Title

def columnTitle(num: int) -> str:
    alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', "H", "I", "J", "K", "L",
                "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    s = ""
    while num > 0:
        r = num % 26
        if r == 0:
            r = 26
            num = num - 26
        s = alphabet[r -1] + s
        num = num // 26
    return s

# =======================================================================================================

# 202. Happy Number

def isHappyNumber(num: int) -> bool:
    n = num
    seen = set()
    while True:
        total = 0
        while n > 0:
            total += (n % 10) ** 2
            n //= 10
        if total == 1: return True
        if total not in seen:
            seen.add(total)
        else:
            break
        n = total
    return False

# Floyds Cycle Detection Algorithm
class Solution:
    def isHappy(self, n: int) -> bool:

        def fun(n: int) -> int:
            n_sum = 0
            while n > 0:
                digit  = n % 10          # Extract last digit
                n_sum += digit * digit   # Add its square
                n     //= 10             # Remove last digit
            return n_sum

        slow = n
        fast = fun(n)   # Start fast one step ahead to avoid trivial slow==fast at init

        while fast != 1 and slow != fast:
            slow = fun(slow)           # 1 step
            fast = fun(fun(fast))      # 2 steps

        return fast == 1   # True if reached 1 (happy), False if cycle detected

print(isHappyNumber(16))



