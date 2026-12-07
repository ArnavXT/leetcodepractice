# Last updated: 12/7/2026, 5:04:31 PM
1class Solution:
2    def differenceOfSum(self, nums: list[int]) -> int:
3        elemSum = 0
4        digSum = 0
5        for i in nums:
6            elemSum += i
7            while i > 0:
8                digSum += i % 10
9                i //= 10
10        return abs(elemSum - digSum)