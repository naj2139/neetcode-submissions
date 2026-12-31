class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        idx = 0
        wordString = '' 
        minLen = min(len(word1), len(word2))
        while idx < minLen:
            wordString += word1[idx] + word2[idx]
            idx += 1
        
        if len(word1) == minLen: # word-1 is small
            wordString += word2[minLen:]
        if len(word2) == minLen:
            wordString += word1[minLen:]
        return wordString