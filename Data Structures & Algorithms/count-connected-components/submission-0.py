class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = defaultdict(list)
        visited = set()
        count = 0

        for i,j in edges:
            adjList[i].append(j)
            adjList[j].append(i)

        def helper(n):
            stack = [n]
            while stack:
                node = stack.pop()
                for neighbor in adjList[node]:
                    if neighbor not in visited:
                        stack.append(neighbor)
                        visited.add(neighbor)
            return 1

        for idx in range(n):
            if idx not in visited:
                visited.add(idx)
                count += helper(idx)

        return count        