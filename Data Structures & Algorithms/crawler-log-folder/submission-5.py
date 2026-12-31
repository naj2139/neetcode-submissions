class Solution:
    def minOperations(self, logs: List[str]) -> int:
        depth = 0
        for idx, step in enumerate(logs):
            if step == '../':
                depth = max(0, depth - 1)
            elif step == './':
                continue 
            else:
                depth += 1
        return depth