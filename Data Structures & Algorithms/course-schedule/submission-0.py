class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = defaultdict(list)
        indegree = defaultdict()

        for idx in range(numCourses):
            indegree[idx] = 0

        for a,b in prerequisites:
            adjList[b].append(a)
            indegree[a] += 1

        queue = deque([])
        for key, val in indegree.items():
            if val == 0:
                print(key, val)
                queue.append(key)

        while queue:
            node = queue.popleft()
            for neighbor in adjList[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        for key, val in indegree.items():
            if val != 0:
                return False

        return True
        