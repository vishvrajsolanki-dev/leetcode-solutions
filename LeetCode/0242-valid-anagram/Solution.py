class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        cnt = {}
        for i in range(len(s)):
            cnt[s[i]] = cnt.get(s[i], 0) + 1
        for i in range(len(t)):
            if cnt.get(t[i], 0) == 0:
                return False
            cnt[t[i]] -= 1
        return True