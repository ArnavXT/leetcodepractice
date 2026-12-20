# Last updated: 12/20/2026, 7:00:52 PM
1class Solution:
2    def isPalindrome(self, x: int) -> bool:
3        if x < 0:
4            return False
5
6        num = x
7        result = 0
8        while(num>0):
9            id = (num%10)
10            result = (result * 10) + id
11            num = num // 10
12
13        return result == x