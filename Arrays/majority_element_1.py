# Given an integer array nums of size n, return the majority element of the array.

# The majority element of an array is an element that appears more than n/2 times in the array. The array is guaranteed to have a majority element.
# Example 1:

# Input: nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]

# Output: 7

# Explanation:

# The number 7 appears 5 times in the 9 sized array

nums = [1, 1, 1, 2, 1, 2]


mje = nums[0]
count = 0
for i in range(len(nums)):
    if nums[i] == mje:
        count += 1
    else:
        count -= 1
        if count == 0:
            mje = nums[i]
            count += 1

print(mje)
