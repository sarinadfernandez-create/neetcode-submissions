class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [0]*(n+1)
        dp[0]=0
        dp[1]=0
        for i in range (2,n+1):
            # cost to get to floor below + cost to get to current floor from that floor
            cost1 = dp[i-1] + cost[i-1]
            cost2 = dp[i-2] + cost[i-2]
            dp[i] = min(cost1,cost2)
        return dp[n]

    # time is O(n) since the work is O(1) per state and you only do the work once per stair and space is O(n) since open calls don't sit and you store O(n+1) states which simplifies to O(n)