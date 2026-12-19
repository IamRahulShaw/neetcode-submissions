class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        while l<r:
            m = (l+r)//2
            if m!=l:
                before_m = m-1
                after_m = m+1
            else:
                before_m = m
                after_m = m+1
            smallest = min(nums[m], nums[before_m], nums[after_m], nums[l], nums[r])
            if  smallest == nums[m]:
                return nums[m]
            elif smallest in (nums[l], nums[before_m]):
                if m!=l:
                    r = m - 1
                else:
                    return nums[m]
            else:
                l = m + 1
        return nums[l]