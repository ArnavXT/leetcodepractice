# Last updated: 12/30/2026, 8:26:32 PM
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        for x in range(len(nums)):
            nums[x] = nums[x]**2
        ans = sorted(nums)
        return ans