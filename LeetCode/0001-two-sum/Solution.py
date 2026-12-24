class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}                        # value -> index
        for i in range(len(nums)):
            need = target - nums[i]      # partner we are looking for
            if need in seen:
                return [seen[need], i]
            seen[nums[i]] = i