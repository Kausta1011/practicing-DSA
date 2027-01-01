# Kadane's Algorithm
# Core
# Given an integer array nums, find the subarray with the largest sum and return the sum of the elements present in that subarray.
# A subarray is a contiguous non-empty sequence of elements within an array.
# Example 1:
# Input: nums = [2, 3, 5, -2, 7, -4]
# Output: 15
# Explanation:
# The subarray from index 0 to index 4 has the largest sum = 15

nums = [2, 3, 5, -2, 7, -4]
count = 0
max_count = float('-inf')
for i in range(len(nums)):
    count += nums[i]
    max_count = max(max_count,count)
    if count < 0:
        count = 0
print(max_count)