class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = defaultdict(list)
        indeg = [0] * numCourses

        for a, b in prerequisites:
            adjList[b].append(a)
            indeg[a] += 1

        queue = deque()
        for idx, val in enumerate(indeg):
            if val == 0:
                queue.append(idx)
        
        path = []
        while queue:
            node = queue.popleft()
            path.append(node)
            for neighbor in adjList[node]:
                indeg[neighbor] -= 1
                if indeg[neighbor] == 0:
                    queue.append(neighbor)

        for val in indeg:
            if val != 0:
                return []

        return path


        