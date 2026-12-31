class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numsCount = defaultdict(int)
        for n in nums:
            numsCount[n] += 1

        numsCount = sorted(
                numsCount.items(),
                key=lambda x: x[1],
                reverse = True)
        
        return [x[0] for x in numsCount[:k]]