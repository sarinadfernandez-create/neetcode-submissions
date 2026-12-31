class Solution:
    def numSquares(self, n: int) -> int:
        i=1
        squares = []
        while i**2 <= n:
            square = i**2
            squares.append(square)
            i+=1
        dp = [0]*(n+1)
        # so that it works for perfect squares
        dp[0] = 0
        for i in range(1,n+1):
            # just putting n as arbitrary max
            MIN = n
            for s in squares:
                if i >= s:
                    curr = dp[i-s] + 1
                    MIN = min(MIN, curr)
            dp[i]=MIN
        return dp[n]
                
        
