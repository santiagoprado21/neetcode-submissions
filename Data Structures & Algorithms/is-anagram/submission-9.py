class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMap = {}

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            if s[i] in hashMap:
                hashMap[s[i]] += 1
            else:
                hashMap[s[i]] = 1

        for j in range(len(t)):
            if t[j] in hashMap and hashMap[t[j]] > 0:
                hashMap[t[j]] -= 1
            else:
                return False

        return True
                
        