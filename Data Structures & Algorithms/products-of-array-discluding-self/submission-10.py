class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        preP, postP = 1, 1
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = preP
            preP *= nums[i]
        
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postP
            postP *= nums[i]

        return res