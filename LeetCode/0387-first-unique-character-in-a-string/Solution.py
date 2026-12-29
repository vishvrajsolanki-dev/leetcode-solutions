class Solution:
    def firstUniqChar(self, s: str) -> int:
        cnt = {}                               # character -> how many times

        for x in s:                            # pass 1: count
            cnt[x] = cnt.get(x, 0) + 1

        for i in range(len(s)):                # pass 2: check in string order
            if cnt[s[i]] == 1:
                return i

        return -1                              # no unique character