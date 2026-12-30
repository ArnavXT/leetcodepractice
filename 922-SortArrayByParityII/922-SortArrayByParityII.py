# Last updated: 12/30/2026, 11:20:45 PM
1class Solution:
2    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
3        n = len(nums)
4        i = 0
5        j = 1
6        while i <n and j <n:
7            if nums[i] % 2 == 0:
8                i+=2
9            elif nums[j] % 2 != 0:
10                j +=2
11            else:
12                nums[i], nums[j]= nums[j], nums[i]
13                i+=2
14                j+=2
15        return nums