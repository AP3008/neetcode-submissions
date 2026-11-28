class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        # Since values are positive. If k = len(nums) then we can divide the list, into all seperate subarrays of size 1, and the answer will be the largest integer in the array. 
        # If k == 1, the answer is the sum of the whol array. 
        # This gives us a search range of the min being the max(nums) and the max being the sum(nums). So we can try and binary search on this range of solutions. 
        # So what we have to do is try to split the subarray into a sum that makes less than or equal to our mid point.
        # then we greedilly try to take all of the elements until we are greater than our limit (mid). If we were able to create a valid subarray then we can switch our mid with our right upper bound, and continue in this search space. If it was not valid we look for a greater value by increasing our lower bound.  
        l, r = max(nums), sum(nums)
        res = r
        def canSplit(largest):
            subarray = 0
            curSum = 0
            for n in nums:
                curSum += n
                if curSum > largest:
                    subarray += 1
                    curSum = n
            # we add 1 to account for the intial subarray that we are using. 
            return subarray + 1 <= k

        while l <= r:
            mid = l+(r-l)//2
            if canSplit(mid):
                res = mid
                r = mid-1
            else:
                l = mid+1
        return res 
        
