class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        idx = start = maxLen = 0
        sLen = len(s)
        chrset = set()

        while idx < sLen:
            if s[idx] in chrset:
                for j in range(start, idx):
                    chrset.remove(s[j])
                    if s[j] == s[idx]:
                        start = j + 1
                        break
            
            chrset.add(s[idx])
            maxLen = max(maxLen, len(chrset))
            idx += 1
        return maxLen