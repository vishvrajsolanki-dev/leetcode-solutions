class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        cnt = {}

        for cur in nums:
            cnt[cur] = cnt.get(cur, 0) + 1
            if cnt[cur] > n // 2:
                return cur