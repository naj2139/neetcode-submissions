class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = defaultdict()

        for idx, n in enumerate(nums):
            need = target - n
            if need in seen:
                return [seen[need], idx]
            seen[n] = idx