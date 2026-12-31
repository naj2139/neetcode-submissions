class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start = 0
        end = len(heights) - 1
        maxArea = 0

        while start < end:
            w = end-start
            h = min(heights[start], heights[end])
            maxArea = max(maxArea, w*h)
            
            if heights[start] < heights[end]:
                start += 1
            elif heights[end] < heights[start]:
                end -= 1
            elif heights[end] == heights[start]:
                start += 1
                end -= 1
        
        return maxArea