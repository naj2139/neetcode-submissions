class Solution:
    def minOperations(self, logs: List[str]) -> int:
        depth = 0
        for idx, step in enumerate(logs):
            if step == '../' and depth >= 0:
                if depth > 0:
                    depth -= 1
            elif step == './':
                pass
            else:
                depth += 1
            print(idx, depth, step)
        return depth