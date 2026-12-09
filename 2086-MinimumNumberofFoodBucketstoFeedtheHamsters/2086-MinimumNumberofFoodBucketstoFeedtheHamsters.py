# Last updated: 12/9/2026, 5:12:11 PM
1class Solution:
2    def minimumBuckets(self, hamsters: str) -> int:
3        if 'HHH' in f'H{hamsters}H':
4            return -1
5        return hamsters.count('H') - hamsters.count('H.H')