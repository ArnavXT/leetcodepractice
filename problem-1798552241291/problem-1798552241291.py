# Last updated: 12/29/2026, 7:20:41 PM
1class Solution:
2    def rearrangeArray(self, nums: list[int]) -> list[int]:
3        n = len(nums)
4        ans  = [0] * n
5        i,j = 0, 1
6        for k in nums:
7            if k > 0:
8                ans[i] = k
9                i += 2
10            else:
11                ans[j] = k
12                j += 2
13        return ans
14