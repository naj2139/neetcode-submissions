class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start = 0
        end = len(numbers) - 1
        while start < end:
            val = numbers[start] + numbers[end]
            if val == target:
                return [start+1, end+1]
            if val > target:
                end -= 1
            if val < target:
                start += 1