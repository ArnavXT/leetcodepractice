# Last updated: 12/30/2026, 8:24:32 PM
class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        return sum(
            int(max(str(x)) * len(str(x))) for x in nums
        )