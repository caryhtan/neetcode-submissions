class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        st = set()
        for n in nums:
            if n not in st:
                st.add(n)
            else:
                return True
        return False