# Last updated: 12/9/2026, 7:32:08 PM
1class Solution:
2    def longestConsecutive(self, nums: list[int]) -> int:
3        longest = 0
4        seen = set(nums)
5        for n in seen:
6            if n-1 not in seen:
7                count = 1
8                while n + 1 in seen:
9                    n +=1
10                    count +=1
11                longest = max(longest, count)
12        return longest