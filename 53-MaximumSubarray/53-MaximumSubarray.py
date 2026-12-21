# Last updated: 12/21/2026, 3:12:41 PM
1class Solution:
2    def maxSubArray(self, nums: list[int]) -> int:
3        cur_sum = 0
4        max_sum = float("-inf")
5        for i in nums:
6            cur_sum += i
7            if max_sum < cur_sum: max_sum = cur_sum
8            if cur_sum < 0: cur_sum = 0
9        return max_sum