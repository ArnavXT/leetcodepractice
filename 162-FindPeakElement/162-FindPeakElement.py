# Last updated: 12/30/2026, 10:39:44 PM
1class Solution:
2    def findPeakElement(self, nums: list[int]) -> int:
3        for i in range(len(nums)):
4            if i == 0 or nums[i] > nums[i-1]:
5                if i == len(nums) - 1 or nums[i] > nums[i + 1]:
6                    return i