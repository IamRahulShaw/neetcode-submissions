class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = left + 1
        profit = 0
        while right < len(prices):
            if prices[left] <= prices[right]:
                profit = max(prices[right]-prices[left], profit)
                right += 1
            else:
                left += 1
                right =left + 1
        return profit