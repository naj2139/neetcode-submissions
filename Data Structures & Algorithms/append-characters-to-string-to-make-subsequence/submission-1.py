class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        tLen = len(t)
        tIdx = 0

        for sIdx, char in enumerate(s):
            if tLen > tIdx and char == t[tIdx]:
                tIdx += 1

        return tLen - tIdx
            
            
