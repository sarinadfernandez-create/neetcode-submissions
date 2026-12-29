from collections import defaultdict

memo = defaultdict(int)

class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 0: return 0
        if n == 0: return 1
        print(memo.values())
        if n in memo:
            return memo[n]
        paths = self.climbStairs(n - 1) + self.climbStairs(n - 2)
        memo[n] = paths
        return paths