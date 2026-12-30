# Last updated: 12/30/2026, 8:27:17 PM
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c = 0
        max_c = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                c += 1
            elif nums[i] != 1:
                max_c = max(max_c,c)
                c = 0
        return max(max_c,c)