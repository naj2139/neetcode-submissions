class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        nums = set(nums)
        maxLen = 0

        for val in nums:
            if val - 1 in nums:
                pass
            else:
                tmp = val
                while tmp in nums:
                    tmp += 1
                
                if maxLen < tmp - val:
                    maxLen = tmp - val

        return maxLen