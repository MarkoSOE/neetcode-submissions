class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = dict()
        b = dict()
        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            if a.get(s[i]):
                a[s[i]] += 1
            else:
                a[s[i]] = 1
        for j in range(len(t)):
            if b.get(t[j]):
                b[t[j]] += 1
            else:
                b[t[j]] = 1
        if a == b:
            return True
        return False
