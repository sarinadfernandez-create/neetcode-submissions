class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l = 0
        seenCounter = Counter()
        seen = set()
        maxlength = 0
        for i,r in enumerate(fruits):
            seenCounter[r] += 1
            seen.add(r)
            while len(seen) > 2:
                seenCounter[fruits[l]]-=1
                if seenCounter[fruits[l]]==0:
                    seen.remove(fruits[l])
                l+=1
            maxlength = max(maxlength, i-l+1)
        return maxlength

