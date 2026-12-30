# Last updated: 12/30/2026, 8:26:52 PM
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left = 0
        right = sum(nums)
        for i in range(len(nums)):
            right -= nums[i]
            if left == right:
                return i
            left += nums[i]
        return -1