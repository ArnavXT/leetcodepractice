# Last updated: 12/25/2026, 10:34:21 PM
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = Counter(s)
        counts = sorted(counts.values())
        d = len(counts)-k
        if d<=0:
            return 0
        return sum(counts[:d])