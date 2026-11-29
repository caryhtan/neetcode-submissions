class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSums = {0 : 1}
        res, curSum = 0, 0
        for n in nums:
            curSum += n
            diff = curSum - k
            res += prefixSums.get(diff, 0)
            # curSum can have a previous count due to negative numbers or zeros.
            prefixSums[curSum] = prefixSums.get(curSum, 0) + 1
        return res