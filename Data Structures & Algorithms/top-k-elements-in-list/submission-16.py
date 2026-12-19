class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = Counter(nums)
        # E.g. nums = [5, 5, 5, 5], max possible frequency is 4, so len(nums) + 1.
        arr = [[] for _ in range(len(nums) + 1)]
        for key, val in dic.items():
            arr[val].append(key)
        res = []
        for i in range(len(arr) - 1, -1, -1):
            for j in range(len(arr[i])):
                res.append(arr[i][j])
                if len(res) == k:
                    return res
