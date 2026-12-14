# Last updated: 12/14/2026, 5:05:11 PM
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def findFirst(nums, target):
            first = -1
            last = -1
            left = 0
            right = len(nums)-1
            while left <= right:
                mid = left + (right - left)//2
                if nums[mid] == target:
                    first = mid 
                    right = mid - 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid -1 
            return first

        def findLast(nums, target):
            first = -1
            last = -1
            left = 0
            right = len(nums)-1
            while left <= right:
                mid = left + (right - left)//2
                if nums[mid] == target:
                    last = mid 
                    left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid -1 
            return last
        first = findFirst(nums,target)
        last = findLast(nums,target)
        return [ first, last]


