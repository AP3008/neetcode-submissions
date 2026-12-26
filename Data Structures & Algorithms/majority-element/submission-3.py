class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        ctr = {}
        res = nums[0]
        for n in nums:
            ctr[n] = ctr.get(n,0)+1
            if ctr[res] < ctr[n]:
                res = n
        return res
