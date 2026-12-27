class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit=0
        buy=prices[0]
        for j in range(1,len(prices)):
            sell=prices[j]
            profit=sell-buy
            max_profit=max(max_profit,profit)
            buy= min(buy,prices[j])
        return max_profit

     


            

               