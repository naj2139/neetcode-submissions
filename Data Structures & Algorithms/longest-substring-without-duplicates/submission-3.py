class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        start = 0
        maxLen = 1
        for i, v1 in enumerate(s):
            length = 1
            for j in range(start,i):
                if v1 == s[j]:
                    start = j+1
                    break
                length += 1
            maxLen = max(maxLen, length)

        return maxLen