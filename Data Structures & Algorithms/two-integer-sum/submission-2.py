class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mMash = {}
        for i, n in enumerate(nums):
            if target-n in mMash:
                return [mMash[target-n], i]
            mMash[n] = i
        return []
