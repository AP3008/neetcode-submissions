class Solution:
    def tribonacci(self, n: int) -> int:
        # Brute force, doens't work we need to dp. 
        # if 0 < n <= 2: return 1
        # elif n == 0: return 0 
        # return self.tribonacci(n-3) + self.tribonacci(n-2) + self.tribonacci(n-1)

        # Since we know n = 3 => res = 2, we can use a counting technique similar to stairs. with a one, two, three instead. We can 
        t = [0,1,1]
        # This would be bottom up, since we have the 
        if n < 3:
            return t[n]
        for i in range(3, n+1):
            t[i%3] = sum(t)
        return t[n%3]
