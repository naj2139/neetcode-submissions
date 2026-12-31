class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums = set(nums)        # fast lookup, no duplicates
        maxLen = 0

        for val in nums:
            # No number right before it, so val starts a sequence
            if val - 1 not in nums:
                tmp = val
                # Count up until the next number is missing
                while tmp in nums:
                    tmp += 1
                # tmp stopped one past the end, so tmp - val is the length
                maxLen = max(maxLen, tmp - val)

        return maxLen

# Time: O(n), only starts count up, so each number is counted once
# Space: O(n) for the set