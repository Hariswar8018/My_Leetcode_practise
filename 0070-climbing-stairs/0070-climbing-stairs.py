class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        memo = {}
        def nas(n):
            if n == 1:
                return 1
            if n == 2:
                return 2
            if n in memo:
                return memo[n]
            else:
                memo[n]= nas(n-2) + nas(n-1)
                return memo[n]
        return nas(n)