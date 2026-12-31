class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        startW = 0
        endW = len(matrix) - 1

        while startW <= endW:
            
            mid = (startW + endW)//2
            
            if matrix[mid][0] == target:
                return True
            
            if matrix[mid][0] < target:
                startW = mid+1

            if matrix[mid][0] > target:
                endW = mid-1

        startH = 0
        endH = len(matrix[endW]) - 1
        
        while startH <= endH:
            
            mid = (startH + endH)//2
            
            if matrix[endW][mid] == target:
                return True
            
            if matrix[endW][mid] < target:
                startH = mid+1

            if matrix[endW][mid] > target:
                endH = mid-1


        return False
            