class Solution:
    def longestPalindrome(self, s: str) -> str:

        maxlength = 1
        corrdinate = (0,1)


        for idx in range(len(s)):
            l = r = idx
            while l >= 0 and r <= len(s)-1:
                if s[l] == s[r]:
                    if r - l + 1 > maxlength:
                        maxlength = r - l + 1
                        corrdinate = (l,r+1)
                else:
                    break
                l -= 1
                r += 1    

        for idx in range(len(s)):
            l = idx
            r = idx + 1
            while l >= 0 and r <= len(s)-1:
                if s[l] == s[r]:
                    if r - l + 1 > maxlength:
                        maxlength = r - l + 1
                        corrdinate = (l,r+1)
                else:
                    break
                l -= 1
                r += 1


        return s[corrdinate[0]:corrdinate[1]]