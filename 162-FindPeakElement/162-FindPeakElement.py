# Last updated: 12/30/2026, 10:44:31 PM
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        low, high = 0, len(nums) - 1

        while low < high:
            middle = (low+high) // 2

            if nums[middle] < nums[middle+1]:
                low = middle+1
            else:
                high = middle
        
        return low