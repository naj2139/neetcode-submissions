class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        idx = 0
        wordString = [] 
        minLen = min(len(word1), len(word2))
        while idx < minLen:
            wordString.append(word1[idx])
            wordString.append(word2[idx])
            idx += 1
        if len(word1) == minLen: 
            wordString.append(word2[minLen:])
        if len(word2) == minLen:
            wordString.append(word1[minLen:])
        return "".join(wordString)