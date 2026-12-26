# Maximum Consecutive Ones

# Basic
# Given a binary array nums, return the maximum number of consecutive 1s in the array.

# A binary array is an array that contains only 0s and 1s.
# Example 1:

# Input: nums = [1, 1, 0, 0, 1, 1, 1, 0]

# Output: 3

# Explanation:

# The maximum consecutive 1s are present from index 4 to index 6, amounting to 3 1s

class Solution:
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        count_max = 0

        for i in nums:

            if i != 1:
                count = 0
            if i == 1:
                count +=1

            if count > count_max:
                count_max = count

        return count_max

ans = Solution().findMaxConsecutiveOnes([1, 1, 0, 0, 1, 1, 1, 0])
print(ans)