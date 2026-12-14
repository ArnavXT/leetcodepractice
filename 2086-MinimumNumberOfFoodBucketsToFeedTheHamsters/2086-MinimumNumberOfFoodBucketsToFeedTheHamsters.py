# Last updated: 12/14/2026, 5:01:38 PM
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in f'H{hamsters}H':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')