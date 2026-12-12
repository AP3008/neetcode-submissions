class Solution:
    def numSquares(self, n: int) -> int:
        # Potentially a Bin. search, we can have max be n and min be 1. We know our answer is within this range always. 
        # Sol: We want to start from n = 1 -> actual n. This is a bottom up approach. We create a dp where every value is the max it can be (n) and we add one extra slot at the end to fit our base case of dp[0] = 0. For every value from 1 to n, we then check from 1 to that value (target) what the square is and if that value - curr square < 0. If it is we break out because we have gotten too far and no point in checking further. If it is not, we then make the dp[target] the min of what it currently stores or 1+dp[target-square]. We do it like this because we are using that sum of values it took to reach [target-square] + 1 because we are including that number + 1 square to reach target. Once we reach n+1 the entire dp is filled with the prior sub problems, and we can simply return dp[n] for the answer at n. 
         # Time complexity: O(n*n^1/2)

        dp = [n] * (n+1)
        dp[0] = 0

        for target in range(1,n+1):
            for s in range(1, target+1):
                square = s*s
                if target - square < 0:
                    break 
                dp[target] = min(dp[target], 1+dp[target-square])
        return dp[n]