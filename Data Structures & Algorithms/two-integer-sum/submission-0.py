class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        answer = 0
        output = []
        for idx_1 in range(0, len(nums)):
            for idx_2 in range(idx_1, len(nums)):
                if idx_1 != idx_2 and nums[idx_1] + nums[idx_2] == target:
                    if len(output) == 0:
                        answer = idx_1
                        output = [idx_1, idx_2]
                        continue
                    if idx_1 < answer:
                        output = [idx_1, idx_2]
        return output


        