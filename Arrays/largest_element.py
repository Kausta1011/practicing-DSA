# Given an array of integers nums, return the value of the largest element in the array
# Example 1:

# Input: nums = [3, 3, 6, 1]

# Output: 6

# Explanation: The largest element in array is 6

class Solution:
    def largest_element(self, nums):

        # return max(nums)
        
        x = nums[0] # float('-inf) / -sys.maxsize

        if len(nums) == 0:
            return -1
        
        for i in nums:
            if i > x:
                x = i

        return x


ans = Solution().largest_element([1,2,3,4,5])
print(ans)