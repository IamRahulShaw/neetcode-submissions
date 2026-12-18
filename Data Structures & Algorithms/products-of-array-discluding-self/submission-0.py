class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)
        # left pass
        left_product = 1
        right_product = 1
        for i in range(len(nums)):
            res[i] *= left_product
            res[-1-i] *= right_product
            left_product *= nums[i]
            right_product *= nums[-1-i]
        return res
        