# Last updated: 12/10/2026, 3:28:27 PM
1class Solution:
2    def findTargetSumWays(self, nums: List[int], target: int) -> int:
3        total = sum(nums)
4
5        if total < abs(target):
6            return 0
7
8        if (total + target) % 2 != 0:
9            return 0
10
11        tar = (total + target) // 2
12
13        dp = [0] * (tar + 1)
14        dp[0] = 1
15
16        for num in nums:
17            for s in range(tar, num - 1, -1):
18                dp[s] += dp[s - num]
19
20        return dp[tar]