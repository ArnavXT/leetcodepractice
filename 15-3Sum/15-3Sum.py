# Last updated: 12/31/2026, 11:38:16 PM
1class Solution:
2    def threeSum(self, nums: list[int]) -> list[list[int]]:
3        l = []
4        n = len(nums)
5        nums.sort()
6        for i in range(n-2):
7            if nums[i] > 0:
8                break
9            if i > 0 and nums[i] == nums[i - 1]:
10                continue
11            left =  i + 1
12            right = n - 1
13            while left < right:
14                tot = nums[i] + nums[left] + nums[right]
15                if tot < 0:
16                    left += 1
17                elif tot > 0:
18                    right -= 1
19                else:
20                    l.append([nums[i], nums[left], nums[right]])
21                    left += 1
22                    right -= 1
23                    while left < right and nums[left] == nums[left - 1]:
24                        left += 1
25        return l
26                