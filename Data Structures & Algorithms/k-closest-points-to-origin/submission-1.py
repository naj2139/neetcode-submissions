class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res, out = [], []
        heapq.heapify(res)

        def calculate(x, y):
            return math.sqrt(pow(x,2) + pow(y,2))
        
        for x, y in points:
            heapq.heappush(res, (calculate(x, y), x, y))

        for _ in range(k):
            _, x, y = heapq.heappop(res)
            out.append([x,y])
        return out

