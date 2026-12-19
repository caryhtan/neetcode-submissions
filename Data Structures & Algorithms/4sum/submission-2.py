class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res, fixed = [], []

        def kSum(k, start, target):
            if k == 2:
                l, r = start, len(nums) - 1
                while l < r:
                    twoSum = nums[l] + nums[r]
                    if twoSum < target:
                        l += 1
                    elif twoSum > target:
                        r -= 1
                    else:
                        res.append(fixed + [nums[l], nums[r]])
                        l += 1
                        r -= 1
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
                return
            
            # Fix one value and leave at least k - 1 values for the next recursive call.
            for i in range(start, len(nums) - (k - 1)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                fixed.append(nums[i])
                kSum(k - 1, i + 1, target - nums[i])
                fixed.pop()
            
        kSum(4, 0, target)
        return res