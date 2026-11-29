class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        last = m + n - 1
        m -= 1
        n -= 1
        while m > -1 and n > -1:
            if nums1[m] >= nums2[n]:
                nums1[last] = nums1[m]
                m -= 1
            else:
                nums1[last] = nums2[n]
                n -= 1
            last -= 1
        # All nums1 elements are placed; overwrite leftover duplicates with remaining nums2 elements.
        while n > -1:
            nums1[last] = nums2[n]
            n -= 1
            last -= 1