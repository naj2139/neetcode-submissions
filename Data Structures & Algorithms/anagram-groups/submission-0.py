class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramsDict = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            anagramsDict[key].append(word)

        return list(anagramsDict.values())
            