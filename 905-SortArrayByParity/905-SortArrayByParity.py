# Last updated: 12/30/2026, 10:50:57 PM
1class Solution:
2    def sortArrayByParity(self, nums: list[int]) -> list[int]:
3        eve = []
4        odd = []
5        for i in range(len(nums)):
6            if nums[i] % 2 == 0:
7                eve.append(nums[i])
8            else:
9                odd.append(nums[i])
10        return eve + odd