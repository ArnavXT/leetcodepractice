# Last updated: 12/30/2026, 11:24:04 PM
1class Solution:
2    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
3        n = len(nums)
4        i, j = 0, 1
5        while i < n and j < n:
6            if nums[i]% 2 == 0:
7                i+=2
8            elif nums[j]%2 != 0:
9                j += 2
10            else:
11                nums[i], nums[j] = nums[j], nums[i]
12                i+=2
13                j+=2
14        return nums