class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums = sorted(nums)
        
        for i1, v1 in enumerate(nums):
            i2 = i1+1
            i3 = len(nums)-1
            while i2 < i3:
                if v1 + nums[i2] + nums[i3] == 0:
                    ans.add((v1, nums[i2], nums[i3]))
                    i2 += 1
                    i3 -= 1
                elif  v1 + nums[i2] + nums[i3] < 0:   
                    i2 += 1
                elif  v1 + nums[i2] + nums[i3] > 0:   
                    i3 -= 1
    
        return [list(a) for a in ans]
