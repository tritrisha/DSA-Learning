class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        def demo(i, a):
            if a==amount:
                return 1

            if i>=len(coins) or a>amount:
                return 0

            if dp[i][a]!=-1:
                return dp[i][a]

            dp[i][a]=demo(i, a+coins[i])+demo(i+1, a)
            return dp[i][a]

        n=len(coins)
        dp=[[-1]*(amount+1) for _ in range(n)]
        return demo(0, 0)
        