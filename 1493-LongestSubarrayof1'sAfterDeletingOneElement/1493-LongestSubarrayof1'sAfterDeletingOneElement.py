# Last updated: 12/16/2026, 9:49:48 AM
1class Solution:
2    def longestSubarray(self, nums: list[int]) -> int:
3        n = len(nums)
4        l = 0
5        zeroes = 0 
6        ans = 0
7        for i in range(n):
8            if nums[i] == 0:
9                zeroes += 1
10            while zeroes > 1:
11                if nums[l] == 0:
12                    zeroes -= 1
13                l += 1
14            ans = max(ans, i-l+1 - zeroes)
15        return ans - 1 if ans == n else ans