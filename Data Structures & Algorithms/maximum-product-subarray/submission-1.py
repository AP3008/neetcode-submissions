class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # we store a res, and a signular prefix which is what we multiply by nums[i] and check if it is greater than the current res. Since there can also be negative numbers we want to store a min that we have found up until this point, because a negative * negative makes a positive so we could get a larger number. 

        prefix = 1
        res = nums[0]
        small = 1

        for n in nums:
            if n == 0: 
                small = 1
                prefix = 1
                res = max(res, 0)
                continue 
            tmp = prefix*n
            prefix = max(prefix*n, small*n, n)
            small = min(tmp, small*n, n)
            res = max(res, prefix)
        return res 