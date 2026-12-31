class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # x = set(s)
        # y = set(t)
        # if not x.issubset(y):
        #     return False
        
        x = {} # x
        y = {} # y
        for idx in range(len(s)):
            if s[idx] not in list(x.keys()):
                x[s[idx]] = 1
            else:
                x[s[idx]] += 1

            if t[idx] not in list(y.keys()):
                y[t[idx]] = 1
            else:
                y[t[idx]] += 1
        return x == y
        