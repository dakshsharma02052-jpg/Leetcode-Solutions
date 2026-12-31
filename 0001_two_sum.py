# LeetCode 1: Two Sum
# Link: https://leetcode.com/problems/two-sum/
# Idea: Store each number we see and its index in a dictionary.
#       For every new number, check if (target - num) is already in the dictionary.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff], i]
            seen[num] = i