class Solution:
    def integerBreak(self, n: int) -> int:
        dp = [0]*(n+1)
        # not super confident on this being the base case
        dp[0]=0
        dp[1]=1
        dp[2]=1
        for i in range(3,n+1):
            a = 3*dp[i-3]
            b = 2*dp[i-2]
            c = i // 2
            d = i // 2 + i % 2
            c = max(c, dp[c])
            d = max(d, dp[d])
            dp[i] = max(c*d, max(a,b))
        
        return dp[n]

        