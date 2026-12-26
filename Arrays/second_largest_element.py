# Given an array of integers nums, return the second-largest element in the array. If the second-largest element does not exist, return -1.
# Example 1:

# Input: nums = [8, 8, 7, 6, 5]

# Output: 7

# Explanation:

# The largest value in nums is 8, the second largest is 7

class Solution:
    def secondLargestElement(self, nums):
        x = nums[0]
        y = float('-inf')

        for i in nums:
            if i < x and i > y:
                y = i

            if i > x and x > y:
                y = x
                x = i
            
        if y == float('-inf'):
            return -1
        
        return y

ans = Solution().secondLargestElement([1,2,3])
print(ans)