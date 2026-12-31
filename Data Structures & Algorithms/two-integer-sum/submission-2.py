class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A = []
        for i, num in enumerate(nums):
            A.append([num, i])

        A.sort()
        i, j = 0, len(nums) - 1
        while i < j:
            cur = A[i][0] + A[j][0] # Addition
            if cur == target:
                return [min(A[i][1], A[j][1]), # Min
                        max(A[i][1], A[j][1])] # Max
            elif cur < target:
                i += 1
            else:
                j -= 1
        return []


        