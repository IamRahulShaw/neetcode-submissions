class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start = 0
        area = 0
        end = len(heights)-1
        while start < end:
            dist = end - start
            min_height = min(heights[start], heights[end])
            area = max(area, dist*min_height)
            if heights[start] <= heights[end]:
                start += 1
            else:
                end -=1
        return area