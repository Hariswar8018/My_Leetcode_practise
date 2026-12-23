class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        memo = {}
        def nas(n):
            if n == 0:
                return 0
            if n == 1:
                return 1
            if n in memo:
                return memo[n]
            else:
                memo[n] = nas(n-1) + nas(n-2)
                return memo[n]

        return nas(n)
        
        