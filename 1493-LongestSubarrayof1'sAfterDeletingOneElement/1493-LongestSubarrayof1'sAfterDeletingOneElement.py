# Last updated: 12/17/2026, 11:52:50 AM
1class Solution:
2    def longestSubarray(self, nums: list[int]) -> int:
3        n,l,zeroes,ans = len(nums),0,0,0
4        for i in range(n):
5            if nums[i] == 0:
6                zeroes += 1
7            while zeroes > 1:
8                if nums[l] == 0:
9                    zeroes -= 1
10                l += 1
11            ans = max(ans, i-l+1 - zeroes)
12        return ans - 1 if ans == n else ans