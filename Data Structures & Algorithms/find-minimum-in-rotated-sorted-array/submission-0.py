class Solution:
    def findMin(self, nums: List[int]) -> int:
        start = 0
        end = len(nums) - 1

        def helper(start, end):
            if start == end:
                return nums[end]
            
            mid = (start + end)//2
            if nums[mid] > nums[end]:
                return helper(mid+1, end)
            else:
                return helper(start, mid)
        
        return helper(start, end)