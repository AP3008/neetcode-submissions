class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)

        for i in range(len(nums)-1,-1,-1):
            for j in range(i, len(nums)):
                if nums[i] < nums[j]:
                    # we have a number greater so we can include it in the array 
                    dp[i] = max(dp[j]+1, dp[i])
        return max(dp)