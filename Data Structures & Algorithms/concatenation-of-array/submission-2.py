class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # return nums+nums # Python trivial solution 

        for i in range(len(nums)):
            nums.append(nums[i])
        return nums 