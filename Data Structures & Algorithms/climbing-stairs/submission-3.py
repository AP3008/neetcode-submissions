class Solution:
    def climbStairs(self, n: int) -> int:
        # We can treat this as a top down DP problem where we need to use the fibonacci sequence. recursivley calling the function minus 1. So from n we can take 1 stair down or 2. 
        #if n < 0: return 0 # We walked too far
        #if n <= 1: return 1 
        #return self.climbStairs(n-1) + self.climbStairs(n-2)

        one, two = 1, 1
        for _ in range(n-1):
            tmp = one 
            one = one + two
            two = tmp 
        return one