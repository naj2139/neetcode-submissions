class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        first = 0
        second = k
        minOps = ops = blocks[first:second].count('W')
        while second < len(blocks):
            if blocks[second] == 'W':
                ops += 1
            if blocks[first] == 'W':
                ops -= 1
            if ops < minOps:
                minOps = ops
            first += 1
            second += 1
        return minOps
        