class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        for idx in range(len(s)):
            l = r = idx
            while l >= 0 and r <= len(s)-1:
                if s[l] != s[r]:
                    break
                else:
                    count += 1
                l -= 1
                r += 1

        for idx in range(len(s)):
            l = idx
            r = idx + 1
            while l >= 0 and r <= len(s) - 1:
                if s[l] != s[r]:
                    break
                else:
                    count += 1
                l -= 1
                r += 1

        return count