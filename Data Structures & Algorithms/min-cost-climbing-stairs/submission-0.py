from collections import defaultdict

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}

        def best(i):
            if i==0 or i==1:
                return 0
            if i in memo:
                return memo[i]
            from_one_below = best(i-1)+cost[i-1]
            from_two_below = best(i-2)+cost[i-2]
            memo[i] = min(from_one_below, from_two_below)
            return memo[i]

        return best(len(cost))