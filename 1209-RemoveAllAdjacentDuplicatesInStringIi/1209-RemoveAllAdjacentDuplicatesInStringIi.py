# Last updated: 12/30/2026, 8:26:08 PM
class Solution:
    def removeDuplicates(self, s: str,k: int) -> str:
        stack = []
        for ch in s:
            if stack and ch == stack[-1][0]:
                stack[-1][1]+=1
                if stack[-1][1] == k:
                    stack.pop()
            else:
                stack.append([ch,1])
        return "".join(ch * count for ch, count in stack)