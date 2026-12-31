class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        numZero = 0
        totalProd = 1
        for n in nums:
            if n != 0:
                totalProd *= n
            else:
                numZero += 1 
            
        if numZero == 0:
            for idx, n in enumerate(nums):
                nums[idx] = int(totalProd/n)
        elif numZero == 1:
            for idx, n in enumerate(nums):
                if n == 0:
                    nums[idx] = totalProd
                    continue
                nums[idx] = 0
        elif numZero > 1:
            return [0] * len(nums)
        
        return nums
            