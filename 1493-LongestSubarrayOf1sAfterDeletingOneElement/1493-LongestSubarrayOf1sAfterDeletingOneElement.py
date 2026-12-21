# Last updated: 12/21/2026, 3:15:20 PM
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n,l,zeroes,ans = len(nums),0,0,0
        for i in range(n):
            if nums[i] == 0:
                zeroes += 1
            while zeroes > 1:
                if nums[l] == 0:
                    zeroes -= 1
                l += 1
            ans = max(ans, i-l+1 - zeroes)
        return ans - 1 if ans == n else ans