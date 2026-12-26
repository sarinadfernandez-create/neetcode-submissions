class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counts = defaultdict(int)
        counts[0] = 1
        prefix = 0
        total = 0
        for x in nums:
            prefix += x
            target = prefix - k
            total += counts.get(target,0)
            counts[prefix] += 1
        return total