class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for s in strs:
            s2 = sorted(s)
            dic["".join(s2)].append(s)
        return list(dic.values())
