# Last updated: 12/16/2026, 9:48:54 AM
1class Solution:
2    def longestSubarray(self, nums: list[int]) -> int:
3        n = len(nums)
4        l = 0
5        zeroes = 0 
6        ans = 0
7
8        for i in range(n):
9            if nums[i] == 0:
10                zeroes += 1
11
12            while zeroes > 1:
13                if nums[l] == 0:
14                    zeroes -= 1
15                l += 1
16
17            ans = max(ans, i-l+1 - zeroes)
18        return ans - 1 if ans == n else ans