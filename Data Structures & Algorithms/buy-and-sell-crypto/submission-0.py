class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum = 0
        buy = prices[0]

        for i in prices:
            buy = min(buy, i)
            maximum = max(maximum, i - buy)

        return maximum
