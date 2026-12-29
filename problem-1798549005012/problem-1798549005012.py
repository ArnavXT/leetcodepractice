# Last updated: 12/29/2026, 6:26:45 PM
1class Solution:
2    def maxProduct(self, nums: list[int]) -> int:
3        max_p = 1
4        min_p = 1
5        res = nums[0]
6        for n in nums:
7            temp = n * max_p
8            max_p = max(temp, min_p * n, n)
9            min_p = min(temp, min_p * n,n)
10            res = max(res, max_p)
11        return res