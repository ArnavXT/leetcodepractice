# Last updated: 12/14/2026, 5:04:37 PM
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        Dict = {}
        seen = set(wordDict)
        return self.dfs(s, seen, Dict)

    def dfs(self, s, seen, Dict):
        if s in Dict:
            return Dict[s]
        if s in seen:
            return True
        for i in range(1, len(s)):
            prefix= s[:i]
            if prefix in seen and self.dfs(s[i:], seen, Dict):
                Dict[s] = True
                return True
        Dict[s] = False
        return False
