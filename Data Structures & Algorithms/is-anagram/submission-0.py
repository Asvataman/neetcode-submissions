class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)
        if len(t) != n:
            return False
        a, b ={}, {}
        for i in range(n):
            if s[i] in a: a[s[i]]+=1
            else: a[s[i]] = 1
            if t[i] in b: b[t[i]]+=1
            else: b[t[i]] = 1
        print(a,b)
        return a == b
