class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        seen = set(nums1)          # values of the first list
        res = set()                # common values, no repeats

        for x in nums2:
            if x in seen:          # is it also in the first list check 
                res.add(x)

        return list(res)           # convert back to list as per que 