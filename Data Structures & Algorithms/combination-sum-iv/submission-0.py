class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # dp counting, store the number of ways there are to reach each possible sum, dp[i] = number of ordered combinations that sum to i 
        # For every sum i, we iterate through nums to figure out If I use n as the last number in the combination, how many ways could I have construted the remaining sum i-n to get a recurrence relation of dp[i] += dp[i-n]
        dp = [0] * (target+1)
        dp[0] = 1

        for i in range(1,target+1):
            for n in nums:
                if i - n >= 0:
                    dp[i] += dp[i-n]
        return dp[target]
