class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicateDict = defaultdict(int)

        for n in nums:
            duplicateDict[n] += 1
            if duplicateDict[n] > 1:
                return True
        return False

        # for count in list(duplicateDict.values()):
        #     if count > 1:
        #         return True
        # return False
        