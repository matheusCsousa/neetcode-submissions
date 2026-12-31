class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for i, n in enumerate(nums):
            if i > 0 and nums[i-1] == n:
                return True
        return False