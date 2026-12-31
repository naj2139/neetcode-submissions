class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if len(s) == 0:
            return 0

        i = start = 0
        maxLen = 1
        n = len(s)
        chrset = set()
        while i < n:
            if s[i] not in chrset:
                chrset.add(s[i])
                maxLen = max(maxLen, len(chrset))
            else:
                for j in range(start, i):
                    chrset.remove(s[j])
                    if s[j] == s[i]:
                        i -= 1
                        start = j + 1
                        break
            i += 1
        return maxLen