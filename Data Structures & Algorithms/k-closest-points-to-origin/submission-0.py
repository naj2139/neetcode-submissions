class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        res = []
        heapq.heapify(res)

        def calculate(x, y):
            return math.sqrt(pow(x,2) + pow(y,2))

        for x, y in points:
            heapq.heappush(res, (calculate(x, y), x, y))

        out = []
        for _, x, y in heapq.nsmallest(k, res):
            out.append([x,y])

        return out

