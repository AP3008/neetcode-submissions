class Solution:
    def rob(self, nums: List[int]) -> int:
        # we know that we can take from the house i or i+1, but if we take from i, we need to increment the pointer up by 1. This means that we just need to see which the max is up till i doing that and we can get teh largest solution. 
        rob1, rob2 = 0, 0

        for n in nums:
            # We can either rob at this house or pass. rob1 is the only one that can rob nums[i] and rob2 is the break that is why we store rob1 = rob2, as on that iteration rob2 was off and on break while rob1 was robbing. We store the best path that we have managed to find in tmp and it becomes, the current best path that we are working with. 
            tmp = max(rob1+n, rob2)
            rob1 = rob2
            rob2 = tmp
        return rob2
            