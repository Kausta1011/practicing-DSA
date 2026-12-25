# Linear Search

# Basic
# Given an array of integers nums and an integer target, find the smallest index (0 based indexing) where the target appears in the array. If the target is not found in the array, return -1
# Example 1:

# Input: nums = [2, 3, 4, 5, 3], target = 3

# Output: 1

# Explanation:

# The first occurrence of 3 in nums is at index 1

class Solution:
    def linearSearch(self, nums, target):
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1

    #Option 2
    def LisearSearch(self, nums, target):
        for i, num in enumerate(nums):
            if num == target:
                return i
        return -1
ans = Solution().LisearSearch([76,56,43,23,21,12],21)
print(ans)