class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adjList = defaultdict(list)
        for i,j in edges:
            adjList[i].append(j)
            adjList[j].append(i)

        parent = {0:None}
        queue = deque([0])

        while queue:
            node = queue.popleft()
            for neighbor in adjList[node]:
                if neighbor not in parent:
                    queue.append(neighbor)
                    parent[neighbor] = node
                elif neighbor != parent[node]:
                    return False

        # tree = n-1 edges + every node reached
        if len(edges) != n-1 or len(parent) != n:
            return False

        return True
