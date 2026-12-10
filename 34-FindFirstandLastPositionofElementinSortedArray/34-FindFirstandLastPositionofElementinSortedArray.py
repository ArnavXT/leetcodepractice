# Last updated: 12/10/2026, 12:04:29 PM
1class Solution:
2    def searchRange(self, nums: list[int], target: int) -> list[int]:
3        def findFirst(nums, target):
4            first = -1
5            last = -1
6            left = 0
7            right = len(nums)-1
8            while left <= right:
9                mid = left + (right - left)//2
10                if nums[mid] == target:
11                    first = mid 
12                    right = mid - 1
13                elif nums[mid] < target:
14                    left = mid + 1
15                else:
16                    right = mid -1 
17            return first
18
19        def findLast(nums, target):
20            first = -1
21            last = -1
22            left = 0
23            right = len(nums)-1
24            while left <= right:
25                mid = left + (right - left)//2
26                if nums[mid] == target:
27                    last = mid 
28                    left = mid + 1
29                elif nums[mid] < target:
30                    left = mid + 1
31                else:
32                    right = mid -1 
33            return last
34        first = findFirst(nums,target)
35        last = findLast(nums,target)
36        return [ first, last]
37
38
39