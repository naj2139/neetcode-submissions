class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        if target > nums[-1]:
            return high+1
        if target < nums[0]:
            return 0
        if target in nums:
            return nums.index(target)


        while low <= high:
            mid = (low + high) // 2

            if target < nums[mid]:
                high = mid - 1

            elif target > nums[mid]:
                low = mid + 1
        
        return low
        