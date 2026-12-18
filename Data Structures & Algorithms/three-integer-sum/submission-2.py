class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        sort_nums = sorted(nums)
        if sort_nums[0] == 0 and sort_nums[len(sort_nums)-1] == 0:
            return [[0, 0, 0]]
        if  sort_nums[0] > 0 or sort_nums[len(sort_nums)-1] < 0:
            return []
        start = 0
        while sort_nums[start] <= 0:
            left = start + 1
            right = len(sort_nums) - 1
            while left < right:
                add = sort_nums[start] + sort_nums[left] + sort_nums[right]
                if add == 0:
                    result.append([sort_nums[start], sort_nums[left], sort_nums[right]])
                    while left < len(sort_nums)-1 and sort_nums[left] == sort_nums[left+1] and right > left:
                        left += 1
                    left += 1
                    right -= 1
                elif add < 0:
                    while left < len(sort_nums)-1 and sort_nums[left] == sort_nums[left+1] and right > left:
                        left += 1
                    left += 1
                else:
                    while sort_nums[right] == sort_nums[right-1] and right > left:
                        right -= 1
                    right -= 1
            while sort_nums[start] == sort_nums[start+1] and sort_nums[start] <= 0:
                start += 1
            start += 1
        return result