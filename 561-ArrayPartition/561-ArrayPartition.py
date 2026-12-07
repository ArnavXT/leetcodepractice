# Last updated: 12/7/2026, 5:09:11 PM
class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        return sum(nums[::2])