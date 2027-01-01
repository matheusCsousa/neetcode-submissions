class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1 for _ in range(len(nums))]
        postfix = [1 for _ in range(len(nums))]
        ans = []
        for i, n in enumerate(nums):
            if i > 0: prefix[i] = prefix[i-1] * n; continue
            prefix[i] = n
            
        for i, n in reversed(list(enumerate(nums))):
            if i < len(nums)-1: postfix[i] = postfix[i+1] * n; continue
            postfix[i] = n
        
        for i, n in enumerate(nums):
            product = 1
            if i > 0:
                product *= prefix[i-1] 
            if i < len(nums)-1:
                product *= postfix[i+1]
            ans.append(product)
        
        return ans